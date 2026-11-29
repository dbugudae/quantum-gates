# Import QuantumCircuit
from qiskit import QuantumCircuit

# Create a circuit with one qubit
qc = QuantumCircuit(1)

# Prepare the input state |1>
qc.x(0)

# Apply the Quantum NOT gate
qc.x(0)

# Import Statevector
from qiskit.quantum_info import Statevector

# Calculate the output statevector
output_state = Statevector.from_instruction(qc)

# Display the output
print(output_state)