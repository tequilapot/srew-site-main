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
g('uptime-profit','From plant uptime to extra monthly profit',
 [[(['Available hours','shift hours x days'],'l'),(['Hours lost','breakdowns and waits'],'b'),(['Uptime %','run hours / planned'],'a')],
  [(['Extra run hours','after improvements'],'l'),(['x Tonnes per hour','x margin per tonne'],'b'),(['Extra monthly profit','compare with cost of fixes'],'d')]],
 note='Fill in your own hours, throughput and margin. Illustrative method.',label='Method to turn higher plant uptime into extra monthly profit')
g('silo-airflow-faults','Silo aeration troubleshooting: where cement flow stops',
 [[(['Blower and filter','intake blocked, belts slipping'],'l'),(['Air line','leaks, wet air, closed valve'],'b'),(['Aeration pad','clogged or torn fabric'],'a')],
  [(['Cement in the cone','packed, damp, bridged'],'d'),(['Outlet and screw','flow slows or stops'],'l'),(['Fix in order','blower, line, pad, cement'],'b')]],
 note='Check the cheapest items first: filter, valves and leaks, then the pad. Illustrative flow.',label='Fault chain for low air pressure and cement blockages in a silo')
g('rmc-30-vs-60','30 cu.m/hr vs 60 cu.m/hr RMC plant: what to compare',
 [[(['Real output','rated x 0.65'],'l'),(['30 cu.m/hr plant','about 20 cu.m/hr real'],'b'),(['60 cu.m/hr plant','about 39 cu.m/hr real'],'b')],
  [(['Land and power','ask the maker for both'],'l'),(['Fleet and silos','trucks decide output'],'a'),(['Daily profit','cu.m x margin per cu.m'],'d')]],
 note='Ratings are nameplate values. Use your own margin and fleet size. Independent illustration.',label='Comparison points for 30 and 60 cu.m/hr RMC plants')
g('tile-adhesive-line','Tile adhesive factory line: dry, grade, store, batch, mix',
 [[(['Wet sand','covered stockpile'],'l'),(['Rotary dryer','below 0.5% moisture'],'b'),(['Screen','2 or 3 grades'],'a')],
  [(['Multi-bin tower','one bin per grade'],'d'),(['Weigh and mix','sand, cement, additives'],'l'),(['Pack','bags or bulk'],'b')]],
 note='Illustrative line for a worked example. SREW supplies dryers, silos, conveyors and structures.',label='Process line of a tile adhesive factory from wet sand to packing')
g('plant-colour-codes','Safety colours, pipe colour codes and load markings',
 [[(['Safety signs','IS 9457 colours and shapes'],'a'),(['Pipe colour codes','IS 2379 band and base colour'],'b'),(['Load markings','safe working load, bin fill'],'d')],
  [(['Walkways and guards','yellow edges, fixed guards'],'l'),(['Flow arrows and labels','content and direction'],'l'),(['Audit monthly','replace faded signs'],'a')]],
 note='Check the current standards for exact shades and layouts.',label='Overview of safety signage, pipe colour coding and load markings in a plant')
g('remote-commissioning','Remote video commissioning: how a session runs',
 [[(['Pre-check','photos, drawings, checklist'],'l'),(['Live video link','site engineer and expert'],'b'),(['Wearable camera','hands free, expert sees'],'a')],
  [(['Guided tests','dry run, load, alarms'],'l'),(['Record and sign off','video and checklist'],'d'),(['Follow up','spares, training, review'],'b')]],
 note='Remote support complements, and does not replace, site visits for major work.',label='Steps of a remote video commissioning session')
