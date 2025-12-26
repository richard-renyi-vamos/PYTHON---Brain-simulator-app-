from brian2 import *

# Define the model parameters
tau = 10*ms
v_rest = -70*mV
v_threshold = -50*mV
v_reset = -80*mV

# The Differential Equation of a neuron's membrane potential
eqs = '''
dv/dt = (v_rest - v) / tau : volt
'''

# Create a group of 10 neurons
G = NeuronGroup(10, eqs, threshold='v > v_threshold', reset='v = v_reset', method='exact')
G.v = v_rest  # Set initial state

# Record the "spikes"
statemon = StateMonitor(G, 'v', record=True)
spikemon = SpikeMonitor(G)

run(50*ms)

# Visualizing the activity
import matplotlib.pyplot as plt
plt.plot(statemon.t/ms, statemon.v[0]/mV)
plt.xlabel('Time (ms)')
plt.ylabel('Membrane Potential (mV)')
plt.show()
