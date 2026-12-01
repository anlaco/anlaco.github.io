#!/usr/bin/env python3
"""Rearranges the Oven Controller example of the solder repository for the
site's screenshots. Only positions change (layout section); nodes and wires
stay as they are. Stored wire bends are dropped so Solder routes them again.

usage: oven-controller-relayout.py "<solder>/examples/oven-controller/Oven Controller.ovi" out.ovi
Then open out.ovi in Solder, press Run, and capture the Front Panel and the
Block Diagram (case frame "Heat")."""
import json, sys
src, dst = sys.argv[1], sys.argv[2]
d = json.load(open(src))
L = d['layout']['diagram']
T, SP, ST, CN, HE, FA = 110, 180, 250, 310, 352, 394
STOP = 470   # row centres
LX, LY, LW, LH = 150, 40, 720, 500                       # while loop
CX, CY, CW, CH = 260, 70, 440, 350                       # case structure
R = CX + CW - 9
def p(k, x, y): L[k].update({'x': x, 'y': y})
L['while-loop_1'].update(x=LX, y=LY, w=LW, h=LH)
L['case-structure_1'].update(x=CX, y=CY, w=CW, h=CH, **{'active-frame': 1})
p('while-loop_1.i', LX+10, LY+LH-26); p('while-loop_1.condition', LX+LW-26, LY+LH-26)
for n, row in (('1', ST), ('2', T), ('3', CN)):
    p('shift-register-left_'+n, LX, row-6); p('shift-register-left_'+n+'.right', LX+LW-16, row-6)
p('tunnel-in_3', LX, SP-5); p('tunnel-in_5', LX, STOP-5)
p('tunnel-out_1', LX+LW-9, HE-5); p('tunnel-out_2', LX+LW-9, FA-5)
# outside the loop
p('const_1', 118, T-8); p('control_1', 100, SP-18); p('enum-const_1', 92, ST-8); p('num-const_1', 124, CN-8)
p('bool-control_1', 96, STOP-18)
p('bool-indicator_1', LX+LW+40, HE-20); p('bool-indicator_2', LX+LW+40, FA-20)
# case tunnels
p('case-structure_1.selector', CX, ST-6)
p('tunnel-in_1', CX, T-5); p('tunnel-in_4', CX, SP-5); p('tunnel-in_2', CX, CN-5)
p('case-tunnel-out_2', R, T-5); p('case-tunnel-out_1', R, ST-5); p('case-tunnel-out_3', R, CN-5)
p('case-tunnel-out_4', R, HE-5); p('case-tunnel-out_5', R, FA-5)
# loop body, outside the case
p('waveform-chart_1', 770, 135); p('indicator_1', 770, 272)
p('num-const_4', 180, 432); p('wait-ms_1', 222, 426)
p('enum-const_10', 640, 444); p('equal_1', 730, 440); p('or-op_1', 790, 458)
# Init
p('enum-const_2', 600, ST-8); p('const_2', 620, T-8); p('num-const_2', 620, CN-8)
# Heat
p('add_1', 330, 99); p('const_3', 290, 128); p('greater-or-equal_1', 440, 140)
p('enum-const_3', 500, 118); p('enum-const_4', 500, 182); p('select_1', 580, 137); p('bool-const_1', 640, HE-8)
# Hold
p('increment_1', 380, CN-8); p('num-const_3', 380, 335); p('greater-or-equal_2', 470, 312)
p('enum-const_5', 500, 118); p('enum-const_6', 500, 182); p('select_2', 580, 137); p('bool-const_2', 640, HE-8)
# Cool
p('sub_1', 330, 103); p('const_4', 290, 128); p('const_5', 380, 165); p('less-or-equal_1', 440, 140)
p('enum-const_7', 500, 118); p('enum-const_8', 500, 182); p('select_3', 580, 137); p('bool-const_3', 640, FA-8)
# Done
p('enum-const_9', 600, ST-8)
d['layout']['wires'] = {}
P = d['layout']['panel']
def q(k, x, y): P[k].update({'x': x, 'y': y})
q('control_1', 40, 40); q('indicator_1', 40, 105)
q('bool-indicator_1', 44, 172); q('bool-indicator_2', 114, 172)
q('bool-control_1', 50, 236); q('waveform-chart_1', 230, 52)
json.dump(d, open(dst, 'w'), indent=2)
