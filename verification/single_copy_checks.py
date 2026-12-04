"""Finite checks of reference moments and single-copy loop-phase estimation."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path

import numpy as np


SEED = 731
ROOT = Path(__file__).resolve().parents[1]


def complex_normal(shape, rng):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def sparse_loop(length, dimension, overlap, angle, rng):
    gram = np.eye(length, dtype=complex)
    for label in range(length):
        successor = (label + 1) % length
        gram[label, successor] = overlap * np.exp(1j * angle * (successor == 0))
        gram[successor, label] = gram[label, successor].conjugate()

    frame = np.linalg.qr(complex_normal((dimension, length), rng))[0]
    return (frame @ np.linalg.cholesky(gram).conj().T).T


def observed_rays(state, copies, rng):
    """Draw the exact ideal selected-ray law, with an irrelevant gauge fixed."""
    dimension = state.size
    gaussian = complex_normal((copies, dimension), rng)
    tangent = gaussian - (gaussian @ state.conj())[:, None] * state[None, :]
    tangent /= np.linalg.norm(tangent, axis=-1)[:, None]
    weight = rng.beta(2, dimension - 1, size=(copies, 1))
    return np.sqrt(weight) * state[None, :] + np.sqrt(1 - weight) * tangent


def covariance(rays):
    copies, dimension = rays.shape
    return dimension * rays.T @ rays.conj() / copies


def overlaps(states):
    return np.sum(states.conj() * np.roll(states, -1, axis=0), axis=1)


def wrap(angle):
    return np.angle(np.exp(1j * angle))


def phase(states):
    edges = overlaps(states)
    if np.any(edges == 0):
        return 0.0
    return wrap(np.sum(np.angle(edges)))


def check_observation_moment(rng):
    dimension = 8
    copies = 50000
    state = complex_normal(dimension, rng)
    state /= np.linalg.norm(state)
    mean = dimension * (np.eye(dimension) + np.outer(state, state.conj())) / (dimension + 1)
    rays = observed_rays(state, copies, rng)
    np.testing.assert_allclose(np.linalg.norm(rays, axis=1), 1, atol=2e-14)
    error = np.linalg.norm(covariance(rays) - mean, ord=2)
    assert error < 0.06
    return {"dimension": dimension, "copies": copies, "operator_norm_error": error}


def check_tangent_moments(rng):
    length, dimension = 4, 6
    states = sparse_loop(length, dimension, 0.21, 0.6, rng)
    radii = (0.08, 0.15, 0.05, 0.10)
    tangent_spectra = []
    for state, radius in zip(states, radii):
        _, _, right = np.linalg.svd(state.conj()[None, :], full_matrices=True)
        basis = right.conj()[1:, :]
        directions = np.vstack((basis, -basis, 1j * basis, -1j * basis))
        tangent_samples = radius * directions
        projected = tangent_samples.T @ tangent_samples.conj() / len(tangent_samples)
        expected = radius**2 * (np.eye(dimension) - np.outer(state, state.conj())) / (dimension - 1)
        np.testing.assert_allclose(tangent_samples.mean(axis=0), 0, atol=1e-15)
        np.testing.assert_allclose(projected, expected, atol=1e-15)
        tangent_spectra.append(tangent_samples)

    max_moment_difference = 0.0
    for label in range(length):
        successor = (label + 1) % length
        left = tangent_spectra[label]
        right = tangent_spectra[successor]
        product = left.conj() @ right.T
        radius_factor = (radii[label] * radii[successor] / (dimension - 1)) ** 2
        overlap = np.vdot(states[label], states[successor])
        exact = radius_factor * (dimension - 2 + abs(overlap) ** 2)
        actual = np.mean(np.abs(product) ** 2)
        max_moment_difference = max(max_moment_difference, abs(actual - exact))
        np.testing.assert_allclose(actual, exact, atol=2e-18)

    return {"dimension": dimension, "max_bilinear_moment_difference": max_moment_difference}


def check_phase_cases(rng):
    cases = ((4, 4, 0.24), (4, 24, 0.24), (8, 24, 0.24), (8, 24, 0.12))
    records = []
    for length, dimension, overlap in cases:
        true_angle = 0.51
        states = sparse_loop(length, dimension, overlap, true_angle, rng)
        np.testing.assert_allclose(wrap(phase(states) - true_angle), 0, atol=3e-14)
        case_errors = []
        for copies in (500, 2000):
            errors = []
            infidelities = []
            verified_remainders = 0
            for _ in range(45):
                estimates = np.array([
                    np.linalg.eigh(covariance(observed_rays(state, copies, rng)))[1][:, -1]
                    for state in states
                ])
                estimate = phase(estimates)
                errors.append(wrap(estimate - true_angle))

                gauges = np.exp(1j * rng.uniform(-np.pi, np.pi, length))
                rotated = np.roll(estimates, 1, axis=0) * gauges[:, None]
                np.testing.assert_allclose(wrap(phase(rotated) - estimate), 0, atol=3e-13)
                np.testing.assert_allclose(wrap(phase(rotated[::-1]) + estimate), 0, atol=3e-13)

                components = np.sum(estimates * states.conj(), axis=1)
                infidelities.extend(1 - np.abs(components) ** 2)
                aligned = estimates / components[:, None]
                error = overlaps(aligned) / overlaps(states) - 1
                if np.max(np.abs(error)) < 0.5:
                    remainder = np.abs(np.angle(1 + error) - error.imag)
                    assert np.all(remainder <= 2 * np.abs(error) ** 2 + 2e-15)
                    remainder_angle = wrap(np.sum(np.angle(1 + error)) - errors[-1])
                    np.testing.assert_allclose(remainder_angle, 0, atol=3e-13)
                    verified_remainders += 1

            rms = float(np.sqrt(np.mean(np.square(errors))))
            case_errors.append(rms)
            records.append({
                "loop_length": length,
                "dimension": dimension,
                "overlap": overlap,
                "copies_per_source": copies,
                "trials": len(errors),
                "rms_circular_error": rms,
                "normalized_rms_circular_error": rms * overlap * np.sqrt(copies / length),
                "mean_ray_infidelity": float(np.mean(infidelities)),
                "checked_quadratic_remainders": verified_remainders,
            })
        assert case_errors[1] < case_errors[0]
    assert sum(record["checked_quadratic_remainders"] for record in records) > 40
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=Path(__file__).with_name("single_copy_results.json")
    )
    args = parser.parse_args()
    rng = np.random.default_rng(SEED)
    sources = ("science/single-copy.md", "verification/requirements.txt", "verification/single_copy_checks.py")
    output = {
        "status": "pass",
        "seed": SEED,
        "source_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in sources},
        "versions": {"python": platform.python_version(), "numpy": np.__version__},
        "observation_moment": check_observation_moment(rng),
        "tangent_moments": check_tangent_moments(rng),
        "phase_cases": check_phase_cases(rng),
    }
    args.output.write_text(json.dumps(output, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Single-copy checks passed for {len(output['phase_cases'])} finite cases.")


if __name__ == "__main__":
    main()
