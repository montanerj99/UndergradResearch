import pygsti
import numpy as np
import ast
import os

def sim_pygsti(ckt_string, benchmarkName, xTalk, gateErr, rnd, idx):

    # class UnitaryOpFactory(pygsti.obj.OpFactory):
    #     def __init__(self):
    #         pygsti.obj.OpFactory.__init__(self, dim=4, evotype="densitymx")
    #
    #     def create_object(self, args=None, sslbls=None):
    #         assert(sslbls is None) # don't worry about sslbls for now -- these are for factories that can create gates placed at arbitrary circuit locations
    #         assert(len(args) == 3)
    #
    #
    #         theta = eval(args[0]) # theta
    #         phi = eval(args[1]) # phi
    #         lamb = eval(args[2]) # lambda
    #
    #         # def Uop(exp):
    #         #     return np.array(_spl.expm(-1j * exp / 2), complex)
    #
    #         u3_unitary = np.array([[np.cos(theta / 2), -1 * np.exp(1j * lamb) * np.sin(theta / 2)],
    #                             [np.exp(1j * phi) * np.sin(theta / 2), np.exp(1j * (lamb + phi)) * np.cos(theta / 2)]])
    #         U = pygsti.tools.unitary_to_pauligate(u3_unitary)
    #
    #         # print( pygsti.tools.is_valid_density_mx( U ))
    #
    #         return pygsti.obj.StaticDenseOp(U, evotype="densitymx")

    def u3_gate(angles=None):
        if angles==None:
            return np.array([[1,0],[0,1]])
        theta = eval(angles[0])
        phi = eval(angles[1])
        lamb = eval(angles[2])

        u3_unitary = np.array([[np.cos(theta / 2), -1 * np.exp(1j * lamb) * np.sin(theta / 2)],
                            [np.exp(1j * phi) * np.sin(theta / 2), np.exp(1j * (lamb + phi)) * np.cos(theta / 2)]])

        return u3_unitary



    # Ga_factory = UnitaryOpFactory()

    nQubits = 5

    c1 = pygsti.obj.Circuit(ckt_string)

    c1 = c1.serialize()

    listOfExperiments = [c1]
    # listOfExperiments.append(c1)

    ''' Noisy model declaration '''

    if xTalk == 1 and gateErr == 0:

        ''' Setting-up 1Q errors '''
        f = open("./error_rates/1Q-all_errors_0.txt", "r")
        all0 = ast.literal_eval( f.read() )
        f.close()

        f = open("./error_rates/1Q-all_errors_1.txt", "r")
        all1 = ast.literal_eval( f.read() )
        f.close()

        f = open("./error_rates/1Q-all_errors_2.txt", "r")
        all2 = ast.literal_eval( f.read() )
        f.close()

        f = open("./error_rates/1Q-all_errors_3.txt", "r")
        all3 = ast.literal_eval( f.read() )
        f.close()

        f = open("./error_rates/1Q-all_errors_4.txt", "r")
        all4 = ast.literal_eval( f.read() )
        f.close()


        ''' 2Q errors '''

        f = open("./error_rates/all_errors_0_1.txt", "r")
        all01 = ast.literal_eval( f.read() )
        f.close()

        f = open("./error_rates/all_errors_1_2.txt", "r")
        all12 = ast.literal_eval( f.read() )
        f.close()

        f = open("./error_rates/all_errors_0_2.txt", "r")
        all02 = ast.literal_eval( f.read() )
        f.close()

        f = open("./error_rates/all_errors_3_4.txt", "r")
        all34 = ast.literal_eval( f.read() )
        f.close()

        # print(all34)
        # exit()

        f = open("./error_rates/all_errors_2_3.txt", "r")
        all23 = ast.literal_eval( f.read() )
        f.close()

        f = open("./error_rates/all_errors_2_4.txt", "r")
        all24 = ast.literal_eval( f.read() )
        f.close()

        cc_mdl1 = pygsti.construction.build_cloud_crosstalk_model(
                    nQubits, ('Gx','Gy','Gcnot', 'Ga'),
                    {
                        # ('Ga',0): all0,
                        # ('Ga',1): all1,
                        # ('Ga',2): all2,
                        ('Ga',3): all3,
                        ('Ga',4): all4,

                        # ('Gcnot',0,1): all01,
                        # ('Gcnot',1,0): all01,
                        #
                        # ('Gcnot',1,2): all12,
                        # ('Gcnot',2,1): all12,
                        #
                        # ('Gcnot',0,2): all02,
                        # ('Gcnot',2,0): all02,

                        ('Gcnot',3,4): all34,
                        ('Gcnot',4,3): all34

                        # ('Gcnot',2,4): all24,
                        # ('Gcnot',4,2): all24,
                        #
                        # ('Gcnot',2,3): all23,
                        # ('Gcnot',3,2): all23,


                    }, nonstd_gate_unitaries={'Ga': u3_gate},
                    availability = { 'Gcnot': [(0,1),(1,2),(0,2),(2,4),(2,3),(3,4),(1,0),(2,1),(2,0),(4,2),(3,2),(4,3)] })

        # cc_mdl1.factories['layers'][('Ga',0)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(0,),Ga_factory,dense=True)
        # cc_mdl1.factories['layers'][('Ga',1)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(1,),Ga_factory,dense=True)
        # cc_mdl1.factories['layers'][('Ga',2)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(2,),Ga_factory,dense=True)
        # cc_mdl1.factories['layers'][('Ga',3)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(3,),Ga_factory,dense=True)
        # cc_mdl1.factories['layers'][('Ga',4)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(4,),Ga_factory,dense=True)

        ds_noisy = pygsti.construction.generate_fake_data(cc_mdl1, listOfExperiments, 100000, seed=8675309, sampleError='multinomial')
        '''creating directories'''
        try:
            os.mkdir("./datasets/")
        except:
            pass

        try:
            os.mkdir("./datasets/xtalk/")
        except:
            pass
        
        ''' saving the datasets in specified directory '''
        pygsti.io.write_dataset("./datasets/xtalk/noisy_" + benchmarkName + "_from_sim.txt", ds_noisy, circuit_list=listOfExperiments)

        results =  cc_mdl1.probs(c1)
        # noisy = []
        print("+++++++++++++++++++++++++++++++++++++++++++++++")
        for key in results:
            # print(key[0])
            if key[0] == '01100':
                print(rnd, idx, "Xtalk --", key, ":", results[key])
                noisy = results[key]
        print("+++++++++++++++++++++++++++++++++++++++++++++++")



    elif xTalk == 0 and gateErr == 1:

        ''' only load-dataset '''
        ds_noisy = pygsti.io.load_dataset("../expr-validation/dataset-from-sims/noisy_" + benchmarkName + "_from_sim.txt")





    ''' ideal model '''

    # cc_mdl2 = pygsti.construction.build_localnoise_model(
    #             nQubits, ('Gx','Gy','Gcnot', 'Ga'),nonstd_gate_unitaries={'Ga': u3_gate},
    #             availability = { 'Gcnot': [(0,1),(1,2),(0,2),(2,4),(2,3),(3,4),(1,0),(2,1),(2,0),(4,2),(3,2),(4,3)] })
    #
    # # cc_mdl2.factories['layers'][('Ga',0)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(0,),Ga_factory,dense=True)
    # # cc_mdl2.factories['layers'][('Ga',1)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(1,),Ga_factory,dense=True)
    # # cc_mdl2.factories['layers'][('Ga',2)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(2,),Ga_factory,dense=True)
    # # cc_mdl2.factories['layers'][('Ga',3)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(3,),Ga_factory,dense=True)
    # # cc_mdl2.factories['layers'][('Ga',4)] = pygsti.obj.EmbeddedOpFactory((0,1,2,3,4),(4,),Ga_factory,dense=True)
    #
    # results =  cc_mdl2.probs(c1)
    # # ideal = []
    # print("+++++++++++++++++++++++++++++++++++++++++++++++")
    # for key in results:
    #     if key[0] == '01100':
    #         print("Ideal -- ", key, ":", results[key])
    #         ideal = results[key]
    # print("+++++++++++++++++++++++++++++++++++++++++++++++")
    #
    # ds_ideal = pygsti.construction.generate_fake_data(cc_mdl2, listOfExperiments, 100000, seed=8675309, sampleError='multinomial')
    # pygsti.io.write_dataset("./datasets/ideal/ideal_" + benchmarkName + "_from_sim.txt", ds_ideal, circuit_list=listOfExperiments)
    # pygsti.io.write("noisy_bv4.txt", ds_ideal, circuit_list=listOfExperiments)
    # exit()


    ''' Comparing noisy and ideal dataset for variation computation '''

    # comparator = pygsti.objects.DataComparator([ds_noisy,ds_ideal])
    # print(benchmarkName, "TVD: ", comparator.get_TVD(c1))
    # print(benchmarkName, "JSD: ", comparator.get_JSD(c1))

    return noisy
