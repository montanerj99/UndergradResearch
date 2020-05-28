import sys
import re
import numpy as np

benchmarkName = sys.argv[1]

f = open( "./cnot-sweep-files/" + benchmarkName + '.qasm', 'r')

pygstiStr = ''

for line in f:

    if line[0:2] == 'u2':
        param0 = 'np.pi/2'
        _line = line[line.find("(")+1:line.find(")")].split(',')
        param1 = _line[0]
        param2 = _line[1]

        if eval(param1) < 0:
            param1 = str( 2*np.pi + eval(param1) )

        if eval(param2) < 0:
            param2 = str( 2*np.pi + eval(param2) )

        qubit = line[line.find("[")+1:line.find("]")]

        pygstiStr = ( pygstiStr + 'Ga;' + param0 + ';' + param1
                                + ';' + param2 + ':' + qubit + '*' )

        # pygstiStr = ( pygstiStr + 'Gi' + ':' + qubit + '*' )

    elif line[0:2] == 'u1':
        param0 = "0"
        param1 = '0'
        param2 = line[line.find("(")+1:line.find(")")]

        if eval(param2) < 0:
            param2 = str( 2*np.pi + eval(param2) )

        qubit = line[line.find("[")+1:line.find("]")]

        pygstiStr = ( pygstiStr + 'Ga;' + param0 + ';' + param1
                                + ';' + param2 + ':' + qubit + '*' )

    elif line[0:2] == 'u3':
        _line = line[line.find("(")+1:line.find(")")].split(',')
        param0 = _line[0]
        param1 = _line[1]
        param2 = _line[2]

        if eval(param1) < 0:
            param1 = str( 2*np.pi + eval(param1) )

        if eval(param2) < 0:
            param2 = str( 2*np.pi + eval(param2) )

        if eval(param0) < 0:
            param0 = str( 2*np.pi + eval(param0) )


        qubit = line[line.find("[")+1:line.find("]")]

        pygstiStr = ( pygstiStr + 'Ga;' + param0 + ';' + param1
                                + ';' + param2 + ':' + qubit + '*' )

        # pygstiStr = ( pygstiStr + 'Gi' + ':' + qubit + '*' )

    elif line[0:2] == 'cx':
        qubits = re.findall('\[.*?\]',line)
        qubits[0] = qubits[0].strip('[')
        qubits[0] = qubits[0].strip(']')
        qubits[1] = qubits[1].strip('[')
        qubits[1] = qubits[1].strip(']')

        pygstiStr = pygstiStr + "Gcnot:" + qubits[0] + ':' + qubits[1] + '*'

f.close()
f = open("./cnot-sweep-files/" + benchmarkName + "_pygsti.txt", 'w')
f.write(pygstiStr)
f.close()
