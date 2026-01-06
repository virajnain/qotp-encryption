#Quantum One-Time Pad Encryption Implementation
import random
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.compiler import transpile

def encode_message(bits):
    qc = QuantumCircuit(len(bits), len(bits))
    for i, b in enumerate(bits):
        if b == 1:
            qc.x(i)
    return qc

def qotp_encrypt(qc):
    key = []
    for i in range(qc.num_qubits):
        a = random.randint(0, 1)  # X key
        c = random.randint(0, 1)  # Z key
        if a == 1:
            qc.x(i)
        if c == 1:
            qc.z(i)
        key.append((a, c))
    return key

def qotp_decrypt(qc, key):
    for i, (a, c) in enumerate(key):
        if c == 1:
            qc.z(i)
        if a == 1:
            qc.x(i)

def measure(qc):
    qc.measure(range(qc.num_qubits), range(qc.num_qubits))

message = [1, 0, 1, 1]
qc = encode_message(message)

key = qotp_encrypt(qc)
qotp_decrypt(qc, key)
measure(qc)

sim = AerSimulator()
compiled = transpile(qc, sim)
result = sim.run(compiled, shots=1).result()
counts = result.get_counts()

print("Original message:", message)
print("Recovered message:", counts)