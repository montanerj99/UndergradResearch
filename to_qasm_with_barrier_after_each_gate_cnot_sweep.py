import sys
import random
import os


bname = str( sys.argv[1]  )

# gap_distance = int(sys.argv[2])
# gap_position = int(sys.argv[3])

nQbits = int( bname[len(bname)-1] )

# nQbits = nQbits + 2

print("Warning: forcibly converting a 3 qubit ckt to 5 qubit one, for allowing cont. CNOT drive on q3 and q4")

fread = open(bname + '.txt', 'r')
nLinesBenchmark = list(range(3,66))

for _iters in range(len(nLinesBenchmark)):
    fread = open(bname + '.txt', 'r')

    try:
        os.mkdir("./cnot-sweep-files/")
    except:
        pass

    fw = open("./cnot-sweep-files/" + str(_iters) + '-' + bname + '.qasm', 'w')

    randomPosition = random.sample(nLinesBenchmark,_iters)

    for count, line in enumerate(fread):
        # print(count)

        if line[0:4] == 'qreg':
            fw.write( line )
            fw.write( "creg cr[" + str(nQbits) + "];\n")
        elif line[0] == "u" or line[0] == "c":
            fw.write( line )
            if count in randomPosition:
                fw.write("cx q[3],q[4];\n")
            fw.write("barrier q[0], q[1], q[2], q[3], q[4];\n")
        else:
            fw.write( line )

    for k in range(nQbits):
        fw.write( "measure q[" + str(k) + "] -> " + "cr[" + str(k) + "];\n")

    fw.close()
    fread.close()

    os.system('python ckt_format_converter_cnot_sweep.py ' + str(_iters) + '-' + bname)
