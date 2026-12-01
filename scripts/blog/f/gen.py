import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from mkdiag import make
D=os.path.join(os.path.dirname(__file__),'..','..','..','public','images','blog','diagrams')
def g(name,*a,**k): make(os.path.join(D,'f-'+name+'.svg'),*a,**k)
g('rmc-consistency-loop','Keeping RMC batches consistent: the control loop',
 [[(['1. Test inputs','sand moisture, grading'],'l'),(['2. Correct recipe','water and weights'],'b'),(['3. Weigh within','tolerance, log it'],'a'),(['4. Mix for set time','per grade'],'l')],
  [(['5. Check slump','first load of the shift'],'l'),(['6. Record batch','ticket and test data'],'b'),(['7. Review variance','daily report'],'a'),(['8. Calibrate on schedule','load cells and meters'],'d')]],
 note='Independent illustration of the quality loop an RMC plant runs under IS 4926. SREW does not make RMC plants.',label='Control loop for consistent ready mixed concrete batches')
g('aeration-blower-system','How a roots blower aerates an ETP or STP tank',
 [[(['Intake filter','and silencer'],'l'),(['Roots blower','duty + standby'],'d'),(['Relief valve and','non-return valve'],'a'),(['Air header','and drop pipes'],'l')],
  [(['Aeration tank','fine bubble diffusers'],'b'),(['Oxygen to','the biology'],'a'),(['Treated water','to clarifier'],'l'),(['Sizing rule','depth x 0.098 bar/m + losses'],'d')]],
 note='Pressure follows submergence depth; airflow follows oxygen demand. Illustrative layout, not a design.',label='Roots blower and diffuser layout for effluent and sewage aeration')
g('wash-water-options','Sand wash water: settling pond or thickener plus filter press',
 [[(['Washer overflow','sand, silt, clay'],'l'),(['Hydrocyclone','recovers fine sand'],'a'),(['Dewatering screen','fine sand to product'],'b'),(['Silt-rich overflow','to settling'],'l')],
  [(['Ponds or thickener','land vs small footprint'],'b'),(['Filter press (if used)','stackable cake'],'l'),(['Clear water','back to the washer'],'d')]],
 note='A hydrocyclone ahead of either option recovers saleable fine sand and shrinks the sludge load.',label='Sand washing wastewater routes: ponds versus thickener and filter press')
g('urban-rmc-dust-noise','Dust and noise control points at an urban RMC plant',
 [[(['Silo vents','bag filters, level alarm'],'a'),(['Aggregate bins','sprinklers, walls'],'l'),(['Weigh hopper, mixer','skirts and dust hood'],'l'),(['Covered conveyors','sealed transfer chutes'],'b')],
  [(['Yard and haul road','paving, water spray'],'l'),(['Wash bay and tanks','closed loop recycling'],'b'),(['Noise at boundary','barriers, layout, limits'],'a'),(['Logs for the board','filters, water, dB(A)'],'d')]],
 note='Illustrative checklist for a pollution control board inspection.',label='Dust and noise control points at an urban ready mix concrete plant')
g('standards-map','Three kinds of rules for RMC and crushing plants in India',
 [[(['Product: BIS codes','IS 4926, 456, 383, 10262','what you make'],'b'),(['Management: ISO','9001, 14001, 45001','how you run'],'a'),(['Environment: approvals','CTE, CTO, Air, Water, Noise','whether you may run'],'d')]],
 note='Check current editions and your state board rules. SREW Projects is ISO 9001:2015 certified.',label='Map of BIS, ISO and pollution control requirements')
g('pulse-jet-baghouse','How a pulse-jet baghouse cleans dusty air',
 [[(['Dusty air in','hoods and ducts'],'l'),(['Filter bags','dust cake on outside'],'b'),(['Clean air out','fan and stack'],'a'),(['Pulse of compressed air','shakes the cake off'],'d')],
  [(['Hopper','dust falls out'],'l'),(['Rotary valve','or screw to bags'],'l'),(['Check weekly','pressure drop, pulse valves'],'a'),(['Combine with','sprays and covers'],'b')]],
 note='Wet scrubbers suit hot, sticky or flammable dust; baghouses suit dry dust.',label='Pulse-jet baghouse operating cycle')
g('scada-plc-hybrid','Hybrid RMC control: PLC for batching, PC for records',
 [[(['Field devices','load cells, gates, drives'],'l'),(['PLC + touch panel','batching and safety'],'d'),(['PC / SCADA','recipes, reports, database'],'a'),(['Dispatch and billing','remote view, secured'],'b')]],
 note='If the PC stops, the PLC finishes the batch and stores data. Illustrative architecture.',label='Hybrid PLC and PC architecture for RMC batching control')
g('automation-payback','Payback on automating batching and conveying',
 [[(['Extra equipment cost','automation minus manual'],'l'),(['Wages saved','workers x wage x 12'],'b'),(['Error and waste','tighter weighing'],'b'),(['Extra running cost','technician, spares, power'],'l')],
  [(['Net yearly savings','savings minus running cost'],'a'),(['Payback in years','extra cost / net savings'],'d'),(['Stress test','volume -20%, wages +5/8/12%'],'l')]],
 note='Fill in your own numbers. Rising wages grow the savings while equipment cost stays fixed.',label='Payback calculation for automated batching and conveying')
