"""Same H/state, alternative subsystem algebras, identical record orbit.

Coordinates change by W = P0 tensor V + P1 tensor I. V fixes the ready
vacuum, but need not commute with conditional H0 outside the occupied orbit.
"""

import json
from pathlib import Path

import numpy as np


I2 = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
NUMBER = np.diag([0., 1.])


def on_qubit(operator, n, site):
    result = np.ones((1, 1))
    for j in range(n):
        result = np.kron(result, operator if j == site else I2)
    return result


def evolve(hamiltonian, t):
    e, v = np.linalg.eigh(hamiltonian)
    return (v*np.exp(-1j*e*t)) @ v.conj().T


def one_excitation_frame(n, mixing):
    """V acts by mixing on the one-excitation sector and fixes all others."""
    if mixing.shape != (n, n):
        raise ValueError("Expected an n by n mixing unitary")
    np.testing.assert_allclose(mixing.conj().T@mixing, np.eye(n), atol=1e-12)
    v = np.eye(2**n, dtype=complex)
    indices = [1 << (n-1-j) for j in range(n)]
    v[np.ix_(indices, indices)] = mixing
    return v


def model(n=2, theta=np.pi/4):
    m = 2**n
    frequencies = np.arange(1, n+1, dtype=float)
    h0 = sum(w*on_qubit(NUMBER, n, j) for j, w in enumerate(frequencies))
    h1 = sum(on_qubit(X, n, j) for j in range(n))
    if n == 2:
        mixing = np.array([[np.cos(theta), -np.sin(theta)],
                           [np.sin(theta), np.cos(theta)]])
    else:
        indices = np.arange(n)
        mixing = np.exp(2j*np.pi*indices[:, None]*indices[None, :]/n)/np.sqrt(n)
    v = one_excitation_frame(n, mixing)
    zero = np.zeros((m, m))
    h = np.block([[h0, zero], [zero, h1]])
    w = np.block([[v, zero], [zero, np.eye(m)]])
    ready = np.zeros(2*m, dtype=complex)
    ready[0] = ready[m] = 1/np.sqrt(2)
    return {"n": n, "h": h, "h_frame": w@h@w.conj().T, "w": w,
            "ready": ready, "h0": h0, "h0_frame": v@h0@v.conj().T,
            "h1": h1, "v": v}


def fragment_state(state, n, site):
    a = np.moveaxis(state.reshape([2]*n), site, 0).reshape(2, -1)
    return a@a.conj().T


def record_metrics(state, n):
    branches = state.reshape(2, -1)
    probabilities = np.sum(abs(branches)**2, axis=1)
    branches = branches/np.sqrt(probabilities[:, None])
    d = []
    for j in range(n):
        delta = fragment_state(branches[0], n, j)-fragment_state(branches[1], n, j)
        d.append(float(np.abs(np.linalg.eigvalsh(delta)).sum()/2))
    return {"distinguishability_each_fragment": d,
            "source_coherence_magnitude": float(abs(np.vdot(branches[1], branches[0])))}


def intervention_transfer(conditional_h, n, sender, receiver, duration):
    vacuum = np.eye(2**n)[:, 0]
    flipped = on_qubit(X, n, sender)@vacuum
    u = evolve(conditional_h, duration)
    receiver_number = on_qubit(NUMBER, n, receiver)
    def probability(state):
        out = u@state
        return float(np.vdot(out, receiver_number@out).real)
    return probability(flipped)-probability(vacuum)


def fixed_controller_check(theta=np.pi/4, duration=np.pi):
    """Staged unitary circuit with a copied setting; not an autonomous clock.

    Work in the source-zero branch, obtainable by a source-pointer reading.
    Compare changing coordinates of all hardware with replacing hardware
    by devices declared local in the alternative environment factors.
    """
    data = model(2, theta)
    v, h0 = data["v"], data["h0"]
    sender = on_qubit(X, 2, 0)
    receiver = on_qubit(NUMBER, 2, 1)
    p0 = I2-NUMBER
    # Tensor order: setting, setting copy, environment (two qubits).
    ready = np.zeros(16, dtype=complex)
    ready[0] = ready[8] = 1/np.sqrt(2)
    copier = np.kron(p0, np.eye(8))+np.kron(NUMBER, np.kron(X, np.eye(4)))
    copied = copier@ready
    setting_one = np.kron(NUMBER, np.eye(8))
    mismatch = np.kron(np.kron(p0, NUMBER)+np.kron(NUMBER, p0), np.eye(4))

    def experiment(h, kick, readout):
        control = (np.kron(p0, np.eye(8))
                   + np.kron(NUMBER, np.kron(I2, kick)))
        out = np.kron(np.eye(4), evolve(h, duration))@control@copied
        q = np.vdot(out, setting_one@out).real
        joint = setting_one@np.kron(np.eye(4), readout)
        return float(np.vdot(out, joint@out).real/q), out

    original, out = experiment(h0, sender, receiver)
    reexpressed, alternate_out = experiment(v@h0@v.conj().T,
                                           v@sender@v.conj().T, v@receiver@v.conj().T)
    replacement, _ = experiment(v@h0@v.conj().T, sender, receiver)
    changed_reader, _ = experiment(h0, sender, v.conj().T@receiver@v)
    return {"original_hardware_conditional_receiver_probability": original,
            "same_hardware_in_alternative_coordinates": reexpressed,
            "replacement_candidate_local_hardware": replacement,
            "same_controller_but_alternative_reader": changed_reader,
            "setting_copy_disagreement_probability": float(np.vdot(out, mismatch@out).real),
            "whole_hardware_covariance_error": float(np.linalg.norm(
                alternate_out-np.kron(np.eye(4), v)@out))}


def run():
    rows = []
    for n in (2, 3, 4):
        data = model(n)
        times = [.3, np.pi/2, 2.4]
        rows.append({"environment_qubits": n,
                     "frame_commutator_H_norm": float(np.linalg.norm(data["w"]@data["h"]
                                                                          -data["h"]@data["w"])),
                     "ready_frame_error": float(np.linalg.norm(data["w"]@data["ready"]-data["ready"])),
                     "record_orbit": [{"time": float(t),
                                       "state_difference": float(np.linalg.norm(
                                           evolve(data["h"], t)@data["ready"]
                                           -evolve(data["h_frame"], t)@data["ready"])),
                                       **record_metrics(evolve(data["h"], t)@data["ready"], n)}
                                      for t in times],
                     "sender_0_to_other_receivers_at_pi": [
                         {"receiver": j,
                          "original": intervention_transfer(data["h0"], n, 0, j, np.pi),
                          "alternative": intervention_transfer(data["h0_frame"], n, 0, j, np.pi)}
                         for j in range(1, n)]})
    return {"status": "exact factorization-ambiguity control; no novelty claim",
            "physical_pair": "One fixed H and ready state per n; W changes candidate observable algebras",
            "scope": "Unperturbed record orbit is identical; off-orbit local interventions are not identified",
            "results": rows, "fixed_physical_controller": fixed_controller_check()}


if __name__ == "__main__":
    result = run()
    Path(__file__).with_name("record_orbit_ambiguity_results.json").write_text(
        json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
