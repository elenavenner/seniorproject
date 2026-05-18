# Note 1: This script was translated from the Matlab version of the tutorial (file Simple_MV_network_Matlab.m)
# Note 2: Different from Matlab where it is optional, the codes in Python MUST be indented
# Note 3: in Python you do not need to finish the line with ";" to prevent that command to be displayed in the terminal.
# Note 4: In Python we need to import all the libraries besides the standard library before we use their functions. In the next line we are importing numpy and giving it the nickname "np"
import numpy as np

## Define the path where files are located
mydir = 'C:/OpenDSS/Training_Material/Python'                                  #   Set Directoty
## Basic definitions
hours = 8760
line_capacity = 15.5
## ****************************************************************************
#                                        Initialize OpenDSS
# *****************************************************************************
import DSSStartup as dsss
DSSStartOK, DSSObj, DSSText = dsss.DSSStartup()
if not DSSStartOK:
    print('Unable to start the OpenDSS Engine')
    import sys
    sys.exit()

DSSText = DSSObj.Text                                                          #   Set up the Text
DSSText.Command = 'clear'                                                      #   Clear text command
DSSText.Command = 'Compile ' + mydir + '/' + 'Simple_MV_network_Python.dss'    #   In Python strings are concatenated with the operator "+" e.g. 'Hello,' + ' World!' = 'Hello, World!'
DSSCircuit = DSSObj.ActiveCircuit                                              #   Set up the Circuit
DSSSolution = DSSCircuit.Solution                                              #   Set up the Solution
ControlQueue = DSSCircuit.CtrlQueue                                            #   Set up the Control
DSSObj.AllowForms = 0                                                          #   no "solution progress" window
## ****************************************************************************
#                                                Start
# *****************************************************************************
DSSText.Command = 'Set ControlMode = time'
DSSText.Command = 'Reset'                                                      #    resetting all energy meters and monitors
DSSText.Command = 'Set Mode = yearly number = ' + str(hours)
#DSSText.Command = 'Set Mode=yearly number=1'

####
#DSSText.Command = 'Set Loadmult=2'
#DSSCircuit.Loads.Name = 'loadC'
#DSSCircuit.Loads.kvar = 5000
#DSSText.Command = 'new generator.gen1 bus1=C phases=3 kV=33 kW=7000 kvar=0 model=1 status=fixed'
#DSSCircuit.Generators.Name = 'gen1'
#Ggrowth = 1
#DSSCircuit.Generators.kW = DSSCircuit.Generators.kW * Ggrowth
#DSSText.Command = 'new loadshape.capacitor npts=8760 interval=1 csvfile=capacitor_year.txt'
#DSSText.Command = 'new load.capacitor bus1=C phases=3 kV=33 kW=0 kvar=-7000 model=1 status=variable year=capacitor'
#DSSText.Command = 'new load.capacitor bus1=C phases=3 kV=33 kW=0 kvar=0 model=1'
####

#ijk = 0
#for i in range(hours):
#    
#    DSSObj.ActiveCircuit.Solution.Solve()
#    DSSCircuit.SetActiveElement('line.lineA-B')
#    powerarray = DSSCircuit.ActiveCktElement.Powers
#    kVAphaseA = np.sqrt(powerarray[0]**2 + powerarray[1]**2)
#    useofAB = (3 * kVAphaseA) / (line_capacity * 1000)
#    
#    if ijk == 0 or ijk > 5:
#        ijk = 0
#        if useofAB > 1:
#            DSSCircuit.Loads.Name = 'capacitor'
#            DSSCircuit.Loads.kvar = -7000
#            
#        if useofAB < 0.7:
#            DSSCircuit.Loads.Name = 'capacitor'
#            DSSCircuit.Loads.kvar = 0
#            
#    DSSCircuit.Loads.Name = 'capacitor'
#    if DSSCircuit.Loads.kvar == -7000:
#        ijk = ijk + 1

DSSObj.ActiveCircuit.Solution.Solve()

## Python allows you to read monitors without the need to export csv files
# This is extremely benefitial when dealing with large amount of simulations
# Meter at the GSP
DSSCircuit.Meters.Name = 'GSP'
EMvalues = DSSCircuit.Meters.RegisterValues
print('Energy Meter at Transformer')
print('Net Energy Imported (+) / Exported (-) from/to GSP: ' + str(EMvalues[0] / 1000) + ' kWh')
print('Reactive Power-h Imported (+) / Exported (-) from/to GSP: ' + str(EMvalues[1] / 1000) + ' kvarh')
print('Max Real Power: ' + str(EMvalues[2] / 1000) + ' kW')
print('Max Complex Power: ' + str(EMvalues[3] / 1000) + ' kVA')
print('Power Losses: ' + str(EMvalues[12] / 1000) + ' kWh')
print('Reactive Losses (+ is inductive): ' + str(EMvalues[13] / 1000) + ' kvarh\n')
EMvalues = None

# Meter at Load B
DSSCircuit.Meters.Name = 'mloadB'
EMvalues = DSSCircuit.Meters.RegisterValues
print('Energy Meter at Load B')
print('Net Energy Imported (+) / Exported (-) from/to GSP: ' + str(EMvalues[0] / 1000) + ' kWh')
print('Reactive Power-h Imported (+) / Exported (-) from/to GSP: ' + str(EMvalues[1] / 1000) + ' kvarh\n')
EMvalues = None

# Meter at Load C
DSSCircuit.Meters.Name = 'mloadC'
EMvalues = DSSCircuit.Meters.RegisterValues
print('Energy Meter at Load C')
print('Net Energy Imported (+) / Exported (-) from/to GSP: ' + str(EMvalues[0] / 1000) + ' kWh')
print('Reactive Power-h Imported (+) / Exported (-) from/to GSP: ' + str(EMvalues[1] / 1000) + ' kvarh')
EMvalues = None

## PQ at the transformer
import ExtractMonitorData as emd
PQSS = emd.ExtractMonitorData(DSSCircuit, 'SS')
PQSS[:, 2:] = PQSS[:, 2:] / 1000
PQSS[:, 8] = PQSS[:, 2] + PQSS[:, 4] + PQSS[:, 6]
PQSS[:, 9] = PQSS[:, 3] + PQSS[:, 5] + PQSS[:, 7]

## Time series results (V and I) for busbar
Vbb = emd.ExtractMonitorData(DSSCircuit, 'Vbb')
Vbb[:, [2,4,6]] = Vbb[:, [2,4,6]] / (33000 / np.sqrt(3)) # Using the funcion sqrt from the library numpy, here nicknamed "np"

## Time series results (taps) for OLTC
Tap = emd.ExtractMonitorData(DSSCircuit, 'Tap')

## Time series results (P and Q) for LineA-B
LineA_B_A = emd.ExtractMonitorData(DSSCircuit, 'LineA-B_A')
LineA_B_A[:, 2:] = + LineA_B_A[:, 2:] / 1000
P_A_B_A = LineA_B_A[:, 2] + LineA_B_A[:, 4] + LineA_B_A[:, 6]
Q_A_B_A = LineA_B_A[:, 3] + LineA_B_A[:, 5] + LineA_B_A[:, 7]
S_A_B_A = np.sqrt(P_A_B_A**2 + Q_A_B_A**2)

LineA_B_B = emd.ExtractMonitorData(DSSCircuit, 'LineA-B_B')
LineA_B_B[:, 2:] = - LineA_B_B[:, 2:] / 1000
P_A_B_B = LineA_B_B[:, 2] + LineA_B_B[:, 4] + LineA_B_B[:, 6]
Q_A_B_B = LineA_B_B[:, 3] + LineA_B_B[:, 5] + LineA_B_B[:, 7]
S_A_B_B = np.sqrt(P_A_B_B**2 + Q_A_B_B**2)
Use_LineA_B = 100 * np.max(np.vstack((S_A_B_A, S_A_B_B)), axis=0) / line_capacity

from matplotlib import pyplot as plt
plt.rc('font', family='Arial')
plt.rc('font', size=14)
plt.rc('figure', figsize=(8,3.5))
plt.plot(range(hours), Use_LineA_B, marker='.')
plt.grid()
plt.xlabel('Hours')
plt.ylabel('Use of Line A-B (%)')
plt.xlim([0, hours])
plt.ylim([0, 140])