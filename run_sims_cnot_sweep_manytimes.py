from sims_pygsti_cnot_sweep import sim_pygsti
import sys
import os
import matplotlib.pylab as plt
import numpy as np
import scipy.io as sio
import shutil

scaleG = float(sys.argv[1])
scaleXtalk = float(sys.argv[2])

# benchmarkName = sys.argv[1]

# # b = ['qft3', 'qft5', 'bv4', 'fredkin3', 'grover3', 'grover4', 'hs2', 'hs4', 'qaoa3', 'qaoa5']
# _xtick = ['000', '001', '010', '011', '100', '101', '110', '111']
# # b = ['qft3', 'qft5', 'bv4', 'grover3', 'grover4', 'hs2', 'hs4', 'qaoa3', 'qaoa5']
# b = ['grvr4qins3','grvr2qins3','grvr1qins3']


Xtalk_tvd = []
Gate_tvd = []
Both_tvd = []

Xtalk_jsd = []
Gate_jsd = []
Both_jsd = []

size = (30,62)
Xtalk_probs = np.zeros(size)


# for benchmarkName in b:
for rnd in range(size[0]):
    os.system('python to_qasm_with_barrier_after_each_gate_cnot_sweep.py grvrqins3')
    for idx in range(1,63):
        benchmarkName = str(idx) + '-' + 'grvrqins3'
        f = open("./cnot-sweep-files/" + benchmarkName + "_pygsti.txt", "r")

        ckt_string = f.read()
        f.close()

        xtalk_probs = sim_pygsti(ckt_string, benchmarkName, 1, 0, rnd, idx )

        Xtalk_probs[rnd][idx-1] = xtalk_probs
    #
    # gate_tvd, gate_jsd = sim_pygsti(ckt_string, benchmarkName, 0, 1, scaleG, scaleXtalk )
    # Gate_tvd.append(gate_tvd)
    # Gate_jsd.append(gate_jsd)


    # both_tvd, both_jsd = sim_pygsti(ckt_string, benchmarkName, 1, 1, scaleG, scaleXtalk )
    # Both_tvd.append(both_tvd)
    # Both_jsd.append(both_jsd)

    # print(benchmarkName, both_tvd)

    # print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
# print("Pre-emptive exit will happen now")
# exit()
''' saving the result matrix ``Xtalk_probs``  as .mat file to plot in MATLAB '''
sio.savemat('cnot_sweep_sims.mat', {'xtalka_probs':Xtalk_probs})


''' deleting the benchmark directory with content '''
shutil.rmtree("./cnot-sweep-files/")
shutil.rmtree("./datasets/")
# ''' Plotting the grouped bar-chart '''
#
# fig, ax = plt.subplots()
# x = list(range(1,66))
# # print(x)
# # print(Xtalk_probs)
# # exit()
# ax.plot(x, Xtalk_probs, linewidth=4)
#
# ax.set(xlabel='# of CNOT', ylabel='Correct output (011) probability',
#        title='Output probability (Gorver 3)')
# ax.grid()
#
# fig.savefig("cnot-sweep-grover3-qinspire.pdf")
# plt.show()
#
# # # set width of bar
# # barWidth = 0.20
# #
# # # set height of bar
# # bars1 = Xtalk_probs[0]
# # bars2 = Xtalk_probs[1]
# # bars3 = Xtalk_probs[2]
# # bars4 = ideal_probs
# # # bars3 = [0.08358590154642045, 0.14767753541883064, 0.39043949762637586, 0.5632525201399798, 0.396635048973895, 0.013993727011643925, 0.5187525745226362, 0.16748927715368003,0.4986333032448093]
# # # bars3 = Both_tvd.copy()
# # # diff = 0
# # # for k in range(len(bars1)):
# # #     diff = diff + (abs(bars3[k]-bars1[k]))
# # # print(diff/10)
# # # exit()
# #
# # # print("Xtalk:", bars1)
# # # print("Gate:", bars2)
# # # print("Both:", bars3)
# #
# # # Set position of bar on X axis
# # r1 = np.arange(len(bars1))
# # r2 = [x + barWidth for x in r1]
# # r3 = [x + barWidth for x in r2]
# # r4 = [x + barWidth for x in r3]
# #
# # f0 =plt.figure(figsize=(20,9))
# # # Make the plot
# # plt.bar(r1, bars1, color='#999999', width=barWidth, edgecolor='white', label='1/4 CNOT')
# # plt.bar(r2, bars2, color='#707070', width=barWidth, edgecolor='white', label='1/2 CNOT')
# # plt.bar(r3, bars3, color='#404040', width=barWidth, edgecolor='white', label='All CNOT')
# # plt.bar(r4, bars4, color='#000000', width=barWidth, edgecolor='white', label='Ideal')
# #
# # # Add xticks on the middle of the group bars
# # plt.xlabel('Output states', fontweight='bold', fontname='Arial', fontsize = 35)
# # plt.xticks([r + 1.5*barWidth for r in range(len(bars1))], _xtick, fontname='Arial', fontsize = 30)
# # plt.ylabel('Probability', fontweight='bold', fontname='Arial', fontsize = 35)
# # plt.yticks(fontname='Arial', fontsize = 35)
# # plt.title("Output probability distribution (Grover 3)", fontweight='bold', fontsize = 35)
# #
# # # Create legend & Show graphic
# # plt.legend(prop={"size":35}, loc=2)
# # f0.savefig("TVD.pdf", bbox_inches = 'tight')
# # plt.show()
