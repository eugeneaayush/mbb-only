from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
ROOT=Path('practice-packages/2026-12')
C=[]
def add(slug,title,session,brief,e1,e2,structures,questions,calcs,push,signals,recommend):
    C.append(dict(slug=slug,title=title,session=session,brief=brief,e1=e1,e2=e2,structures=structures,questions=questions,calcs=calcs,push=push,signals=signals,recommend=recommend))
add('camille-case-2026-12-02','Harbor Clinics | Restore the margin','Camille Watts • Wed 2 Dec 2026 • 12:00 PM ET • 25 minutes',
'''Harbor Clinics operates a network of outpatient clinics. Annual operating profit has fallen even though patient visits and reimbursement have held steady. The COO wants to restore annual operating profit to at least $1.90 million without reducing clinical quality or patient access.

What caused the decline, and which of the two proposed programs, if either, should Harbor implement? Evaluate the steady annual run rate; report one-time implementation spending separately.''',
('Exhibit 1 | Operating performance',[
['Metric','Prior year','Current year'],['Completed visits / year','48,000','48,000'],['Net revenue / visit','$150','$150'],['Clinical supplies / visit','$24','$34'],['Variable staffing / visit','$30','$35'],['Fixed overhead / year','$2,208,000','$2,448,000']],
'All figures are exact. These are the only revenues and operating costs. Staffing excludes fixed overhead. The two years cover the same clinics and service mix.'),
('Exhibit 2 | Proposed programs',[
['Input','Supply program','Staffing program'],['Reduction in cost / visit','$8','$4'],['Recurring program fee / year','$60,000','$36,000'],['One-time setup payment','$80,000','$40,000']],
'Both programs can start immediately, run for the full year, and can be combined without overlap. Savings apply to all current visits. Volume, reimbursement and fixed overhead stay unchanged. Quality and access are maintained in the base case; validate this in rollout. Fees are additional operating costs. Setup is a cash payment outside the run-rate profit target; ignore taxes, depreciation and financing.'),
[
'Profit bridge: separate visit volume and reimbursement from supply cost, staffing cost and overhead; then test feasible savings against the $1.90m target. Hypothesis: unit costs explain most of the loss because visits and reimbursement are flat.',
'Decision-led: compare neither / supplies / staffing / both on net annual benefit, implementation cash and clinical constraints; use the year-on-year cost bridge to confirm which problems each option addresses.'
],
['What would you investigate to explain the profit decline?','Using Exhibit 1, quantify the decline and its drivers.','Using Exhibit 2, which programs meet the target and what is the setup payback?','What must the COO validate, and what do you recommend?'],
[
'Revenue in either year = 48,000 × $150 = $7,200,000.',
'Prior variable cost = 48,000 × ($24 + $30) = $2,592,000. Prior profit = $7,200,000 − $2,592,000 − $2,208,000 = $2,400,000.',
'Current variable cost = 48,000 × ($34 + $35) = $3,312,000. Current profit = $7,200,000 − $3,312,000 − $2,448,000 = $1,440,000.',
'Profit decline = $2,400,000 − $1,440,000 = $960,000: supplies 48,000 × $10 = $480,000; staffing 48,000 × $5 = $240,000; overhead = $240,000.',
'Supply program: 48,000 × $8 − $60,000 = $324,000 net annual benefit; run-rate profit = $1,764,000.',
'Staffing program: 48,000 × $4 − $36,000 = $156,000 net annual benefit; run-rate profit = $1,596,000.',
'Both: $324,000 + $156,000 = $480,000 benefit; run-rate profit = $1,920,000, or $20,000 above target. Neither and either single program fail.',
'Setup cash = $80,000 + $40,000 = $120,000. Simple incremental payback = $120,000 / $480,000 = 0.25 years = 3 months, assuming even monthly benefits.',
'First-year cash after setup = $1,920,000 − $120,000 = $1,800,000 under the stated cash convention; do not confuse this with run-rate profit.'
],
[
('Is this a revenue problem?','No in the supplied data: volume, revenue per visit and mix are unchanged; the $960,000 decline comes entirely from costs.'),
('Does either program alone work?','No. Supplies alone gives $1,764,000 and staffing alone $1,596,000; both are needed for $1,920,000.'),
('What if gross savings are 10% below plan?','Gross savings = 48,000 × $12 = $576,000; at 90% delivery, $518,400 less $96,000 fees = $422,400. Profit becomes $1,862,400, missing target by $37,600.'),
('What should the pilot measure?','Supply cost per visit, staffing cost per visit, waiting times, adverse events and revisit rates. Check procurement reliability and whether staffing savings reflect genuine scheduling efficiency.'),
('Can the COO promise the target with confidence?','The base case meets it by only $20,000. Validate savings and negotiate contingent fees or identify an overhead opportunity before making an unconditional promise.')
],
['Strong: builds the exact $960,000 bridge, recommends both on net savings, and distinguishes run rate from setup cash.','Red flag: counts gross savings as profit and omits recurring fees.','Red flag: calls the plan a failure using first-year cash against the explicitly steady-state target, or ignores quality.'],
'Implement both programs, subject to a quality-preserving pilot: annual run-rate operating profit reaches $1.92m; $120,000 setup pays back in 3 months. The $20,000 cushion makes savings delivery the key risk.')
add('santiago-case-2026-12-04','Palmetto Lodge | Enter the market?','Santiago Forero • Fri 4 Dec 2026 • 11:30 AM ET • 25 minutes',
'''Palmetto Hospitality is considering a 150-room lodge beside a technical training campus in South Florida. The campus attracts trainees and temporary contractors, but no room demand is guaranteed.

Should Palmetto invest? Management requires simple payback of no more than five years. Use the forecast operating year as the recurring annual cash flow, account for seasonal room limits, and identify the key risk before committing.''',
('Exhibit 1 | Annual demand and seasonality',[
['Demand source','People per group','Nights per person','Groups / year'],['Trainees','120','5','30'],['Contractors','1,800','8','1']],
'The contractor row is one annual group, not 1,800 groups. One person uses one room. The demand sources contain different people; there is no double counting. All demand is willing to pay the proposed rate and would use this lodge if a room is available.\n\nSeasonal allocation of the same demand (do not add it again):\n\n| Season | Nights / year | Requested rooms / night |\n|---|---:|---:|\n| Peak | 120 | 180 |\n| Off-peak | 240 | 45 |\n\nUse a 360-night operating year. Rooms cannot be carried between nights, and denied bookings do not shift to off-peak.'),
('Exhibit 2 | Investment and cash economics',[
['Input','Value'],['Available rooms / night','150'],['Realized room revenue / occupied night','$96'],['Variable cash cost / occupied night','$32'],['Fixed cash operating cost / year','$1,123,200'],['Total initial investment','$3,240,000'],['Maximum simple payback','5 years']],
'The investment includes all opening costs and working capital. Cash flows are steady from year one. No other revenues, costs, taxes, financing, replacement capital or terminal proceeds enter this payback exercise. Fixed cost is unchanged at all occupancy levels discussed. Do not calculate an IRR from simple payback.'),
[
'Demand-to-returns: size training and contractor room-nights, constrain them by nightly capacity, calculate contribution less fixed cost, then compare payback with the hurdle. Hypothesis: seasonal overflow could invalidate an attractive annual average.',
'Investment-led: assess customer demand and willingness to pay; ability to serve by season; cash economics and payback; downside risks and contract protections. Separate the forecast market from realized sales.'
],
['What would determine whether this lodge is an attractive investment?','Use Exhibit 1 to size annual demand. Can all of it be served?','Use Exhibit 2 to calculate annual cash flow and payback.','What could change the decision, and what is your recommendation?'],
[
'Trainee demand = 120 × 5 × 30 = 18,000 room-nights. Contractor demand = 1,800 × 8 × 1 = 14,400. Total = 32,400 room-nights.',
'Seasonal cross-check: peak requests = 120 × 180 = 21,600; off-peak = 240 × 45 = 10,800. Total = 32,400, matching the customer build.',
'Peak rooms sold = 120 × min(180, 150) = 18,000. Off-peak sold = 240 × min(45, 150) = 10,800. Total sold = 28,800 room-nights.',
'Lost peak demand = 120 × (180 − 150) = 3,600 room-nights. Available room-nights = 150 × 360 = 54,000; occupancy = 28,800 / 54,000 = 53 1/3%.',
'Revenue = 28,800 × $96 = $2,764,800. Variable cost = 28,800 × $32 = $921,600. Contribution = $1,843,200.',
'Annual operating cash flow = $1,843,200 − $1,123,200 = $720,000.',
'Simple payback = $3,240,000 / $720,000 = 4.5 years. This meets the five-year ceiling.',
'Hurdle cash flow = $3,240,000 / 5 = $648,000. Required sold nights = ($1,123,200 + $648,000) / ($96 − $32) = 27,675.',
'Base-case headroom = 28,800 − 27,675 = 1,125 sold nights. With peak sales unchanged at 18,000, off-peak sales must be at least 9,675, or 40.3125 rooms per night.'
],
[
('Why not use 32,400 sold room-nights?','Nightly capacity binds in peak season. Annual spare capacity cannot recover 3,600 peak room-nights; ignoring this overstates cash flow by 3,600 × $64 = $230,400.'),
('Does low average occupancy prove excess capacity?','No. Average occupancy is 53 1/3%, but peak nights sell out. Size and economics depend on the demand pattern, not just an annual average.'),
('What happens if off-peak requests fall 20%?','Off-peak sales = 10,800 × 80% = 8,640; total sales = 26,640. Cash flow = 26,640 × $64 − $1,123,200 = $581,760. Payback = $3,240,000 / $581,760 = 5.5693 years: reject under the stated hurdle.'),
('What should be secured before investment?','Validate training calendars, contractor demand and competitor responses; seek minimum room-night commitments, especially off-peak. Confirm construction costs and ability to charge $96.'),
('Does a 4.5-year payback establish investment value?','It passes the specified screen. It does not establish NPV or IRR; a full approval would also examine discount rate, asset life, maintenance capital and terminal value.')
],
['Strong: reconciles both demand builds, caps sales by season and gives a conditional invest recommendation tied to 4.5 years.','Red flag: multiplies total requested nights by price without removing peak overflow.','Red flag: equates positive profit or simple payback with a proven IRR or ignores the five-year hurdle.'],
'Proceed conditionally: 28,800 sold room-nights generate $720,000 annual cash flow and 4.5-year payback. Secure off-peak demand before committing; a 20% off-peak fall pushes payback to about 5.57 years.')
add('shivam-case-2026-12-04','Sunline Nutrition | Unblock the line','Shivam Singh • Fri 4 Dec 2026 • 2:00 PM ET • 30 minutes',
'''Sunline Nutrition makes single-serving drink sachets on one production line. Customers order 144,000 sachets per month, but the plant has been unable to supply them all. Management is choosing between two changes to its sealing station.

Which change should Sunline choose to meet current monthly demand and maximize incremental monthly cash contribution? Diagnose the constraint and assess how a near-term increase in demand to 150,000 sachets per month would affect your answer.''',
('Exhibit 1 | Current production line',[
['Station (in order)','Rate when running','Effective uptime'],['Filling','1,500 sachets / hour','90%'],['Sealing','1,000 sachets / hour','75%'],['Packing','1,200 sachets / hour','90%']],
'Each station is scheduled for 160 hours per month. Uptime is the share of scheduled time available for production. Buffers fully decouple station downtime; there are no other line-balancing losses. One sachet passes through all three stations, with no rejects or rework. No opening inventory or outsourcing is available. Demand not filled within the month is lost.'),
('Exhibit 2 | Sealing alternatives and economics',[
['Input','Preventive-care plan','Faster sealer'],['Sealing rate when running','1,000 sachets / hour','1,400 sachets / hour'],['Sealing effective uptime','90%','75%'],['Added recurring cash cost / month','$4,000','$16,000']],
'These alternatives are mutually exclusive. Both start immediately, need no upfront payment, and have no other costs. The filling and packing stations stay unchanged. Each sachet sold earns $3.50 cash contribution before these added recurring costs, after all other variable costs. Existing fixed costs do not change. All output up to demand sells at this same contribution. Assume level demand and capacities within each month.'),
[
'Flow-first: map filling → sealing → packing; calculate each effective capacity; identify the bottleneck; then compare feasible incremental sales less recurring costs under each option. Hypothesis: sealing uptime is limiting output.',
'Decision-first: compare current line, preventive care and faster sealing on demand served, incremental cash contribution and implementation reliability; test the 150,000-sachet demand scenario and whether another station becomes limiting.'
],
['What would you investigate to explain the delivery shortfall?','Use Exhibit 1 to locate and quantify the bottleneck.','Use Exhibit 2 to compare both options at current demand.','Reassess at 150,000 monthly demand; what do you recommend now and later?'],
[
'Filling capacity = 1,500 × 160 × 90% = 216,000 sachets / month.',
'Sealing capacity = 1,000 × 160 × 75% = 120,000. Packing capacity = 1,200 × 160 × 90% = 172,800.',
'Current line capacity = min(216,000, 120,000, 172,800) = 120,000. Current unmet demand = 144,000 − 120,000 = 24,000. Baseline contribution = 120,000 × $3.50 = $420,000 / month.',
'Preventive care sealing capacity = 1,000 × 160 × 90% = 144,000. Line capacity = 144,000; sales = 144,000. Contribution after fee = 144,000 × $3.50 − $4,000 = $500,000. Increment = $80,000 / month.',
'Faster sealing capacity = 1,400 × 160 × 75% = 168,000. Line capacity = 168,000, below packing at 172,800. Sales at current demand = 144,000. Contribution after fee = 144,000 × $3.50 − $16,000 = $488,000. Increment = $68,000 / month.',
'At 144,000 demand: choose preventive care; both meet demand, but care earns $12,000 more per month.',
'At 150,000 demand: preventive care still sells 144,000 and earns $500,000; faster sealer sells 150,000 and earns 150,000 × $3.50 − $16,000 = $509,000. Faster sealer now wins by $9,000 / month and meets all demand.',
'Economic switch point for demand between 144,000 and 168,000: (demand − 144,000) × $3.50 = $16,000 − $4,000 = $12,000; demand = 147,428 4/7 sachets. With whole units, faster sealer first wins at 147,429.'
],
[
('Why not upgrade filling?','It can already process 216,000 sachets monthly; extra filling capacity cannot raise the sealing-constrained line output.'),
('Can we value all 48,000 extra units of faster-sealer capacity?','Not at current demand. Only 24,000 incremental sales are available; the rest is unused capacity, not earned contribution.'),
('Would packing become the new bottleneck with the faster sealer?','No. Packing capacity is 172,800 and sealing is 168,000; sealing still limits the line.'),
('What if preventive-care uptime reaches only 85%?','Capacity becomes 1,000 × 160 × 85% = 136,000. Net contribution = 136,000 × $3.50 − $4,000 = $472,000; incremental benefit is $52,000, and unmet demand is 8,000. Faster sealing would be preferable at $488,000 under its base assumptions.'),
('What should management do before choosing?','Validate uptime estimates and demand commitments, pilot the care plan, and review delivery variability. At 144,000 the plan has no capacity buffer; if 150,000 is committed, choose the faster sealer for service and cash contribution.')
],
['Strong: calculates effective station capacity, caps sales at demand and changes the choice at 150,000 with a $9,000 advantage.','Red flag: uses nameplate rates alone or averages capacities across stations.','Red flag: values unsold spare capacity as revenue, or subtracts the added fee twice.'],
'Choose preventive care at current demand: +$80,000 monthly contribution versus +$68,000 for faster sealing. Choose faster sealing if 150,000 monthly demand is committed: it serves demand and earns $9,000 more per month than care.')

styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='KickerX',fontName='Helvetica-Bold',fontSize=9,textColor=colors.HexColor('#167c80'),spaceAfter=12))
styles.add(ParagraphStyle(name='TitleX',fontName='Helvetica-Bold',fontSize=24,leading=29,textColor=colors.HexColor('#162c45'),spaceAfter=18))
styles.add(ParagraphStyle(name='BodyX',fontName='Helvetica',fontSize=11,leading=16,spaceAfter=11,textColor=colors.HexColor('#233247')))
styles.add(ParagraphStyle(name='SmallX',fontName='Helvetica',fontSize=9.8,leading=14,spaceAfter=9,textColor=colors.HexColor('#233247')))
styles.add(ParagraphStyle(name='HeadX',fontName='Helvetica-Bold',fontSize=13,leading=17,spaceAfter=10,textColor=colors.HexColor('#162c45')))
def para(t,style='BodyX'):return Paragraph(escape(t).replace('\n','<br/>'),styles[style])
def table(rows):
    n=len(rows[0]); widths=([90,414] if rows[0][0]=='Elapsed' else [235,120,149] if n==3 else [275,229] if n==2 else [160,118,118,108])
    tab=Table([[para(str(x),'SmallX') for x in row] for row in rows],colWidths=widths,hAlign='LEFT')
    tab.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e5eff4')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),3),('LINEBELOW',(0,0),(-1,0),1,colors.HexColor('#aec4d0')),('LINEBELOW',(0,1),(-1,-1),.4,colors.HexColor('#dbe3e8'))]))
    return tab

def footer(c,doc):
    c.setStrokeColor(colors.HexColor('#dbe3e8'));c.line(54,43,558,43)
    c.setFont('Helvetica',8);c.setFillColor(colors.HexColor('#63758a'))
    c.drawString(54,29,'AAYUSH TULI  |  ORIGINAL PEER PRACTICE  |  FICTIONAL DATA')
    c.drawRightString(558,29,f'{doc.page} / 6')

for d in C:
    md=[];story=[]
    def page(label,title):
        if story:story.append(PageBreak());md.append('\n---\n')
        story.extend([para(label,'KickerX'),para(title,'TitleX')]);md.extend([f'# {title}',f'\n{label}\n'])
    def p(t,small=False): story.append(para(t,'SmallX' if small else 'BodyX'));md.append(t+'\n')
    def h(t):story.append(para(t,'HeadX'));md.append('## '+t+'\n')
    def t(rows):
        story.append(table(rows));story.append(Spacer(1,18))
        md.append('\n'.join(['| '+' | '.join(row)+' |' for row in rows[:1]]+['|'+'---|'*len(rows[0])]+['| '+' | '.join(row)+' |' for row in rows[1:]])+'\n')
    page('CANDIDATE BRIEF  •  PAGE 1 ONLY AT START',d['title'])
    p(d['session'],True)
    for s in d['brief'].split('\n\n'):p(s)
    for num,k in enumerate(['e1','e2'],1):
        title,rows,note=d[k];page(f'CANDIDATE EXHIBIT {num}  •  RELEASE WHEN ASKED',title)
        t(rows)
        if '| Season |' in note:
            pre,rest=note.split('\n\nSeasonal allocation');p(pre,True)
            p('Seasonal allocation of the same demand (do not add it again):',True)
            t([['Season','Nights / year','Requested rooms / night'],['Peak','120','180'],['Off-peak','240','45']])
            p('Use a 360-night operating year. Rooms cannot be carried between nights, and denied bookings do not shift to off-peak.',True)
        else:p(note,True)
    page('INTERVIEWER ONLY  •  SPOILERS BEGIN HERE','Run the 15-minute case')
    p('Send this full packet to the designated interviewer for advance preparation. The candidate sees page 1 first, then pages 2 and 3 sequentially. Keep pages 4–6 hidden until the attempt is complete. This is a shortened interviewer-led case, not a full mock.',True)
    t([['Elapsed','Action / exact question'],['0:00–1:00','Read brief; take clarifying questions.'],['1:00–3:00','Allow exactly 2:00 silent structure preparation.'],['3:00–4:00',d['questions'][0]],['4:00–7:00','Release Exhibit 1. '+d['questions'][1]],['7:00–11:00','Release Exhibit 2. '+d['questions'][2]],['11:00–14:00','Ask final question and 1–2 push questions: '+d['questions'][3]],['14:00–15:00','Stop analysis; ask for a 60-second answer-first recommendation.']])
    h('Two acceptable structures')
    for i,s in enumerate(d['structures'],1):p(str(i)+'. '+s,True)
    p('Do not reveal these structures before the candidate attempts one. Answer clarification questions from the printed assumptions; say when data are unavailable. Give no solution hints during the timed attempt. At time, stop and log any unfinished step. The remaining '+('15' if 'shivam' in d['slug'] else '10')+' minutes of the booked slot are available for feedback and discussion.',True)
    page('INTERVIEWER ONLY  •  EXACT ANSWER KEY','Worked calculations')
    for i,s in enumerate(d['calcs'],1):p(str(i)+'. '+s,True)
    page('INTERVIEWER ONLY  •  USE SELECTIVELY','Push questions & feedback')
    for q,a in d['push']:p(q+'\n'+a,True)
    h('Three scoring signals')
    for s in d['signals']:p(s,True)
    h('Good closing answer')
    p(d['recommend'],True)
    p('Close feedback: quote one strong move and one observed gap, then ask the candidate to redo that step in 60 seconds; record the result without inflating the score.',True)
    stem=ROOT/d['slug'];stem.with_suffix('.md').write_text('\n'.join(md))
    doc=SimpleDocTemplate(str(stem.with_suffix('.pdf')),pagesize=(612,792),rightMargin=54,leftMargin=54,topMargin=49,bottomMargin=57,title=d['title'],author='Aayush Tuli | peer practice')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
print('Built',len(C),'packages')
