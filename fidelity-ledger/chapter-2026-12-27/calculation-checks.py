"""Recompute the financial examples retained in the edited references from the stated source inputs."""
from decimal import Decimal as D
from math import isclose
def check(label, actual, target, tol=0.00000001):
 assert isclose(actual, target,rel_tol=0,abs_tol=tol),(label,actual,target)
 print(label,actual,'OK')
def sowell():
 # Chs. 4, 6 and 8
 check('Same principal, different loan counts',50*100,5_000)
 check('Markup on cost', (15-10)/10,.50)
 check('Margin on sales', (15-10)/15,1/3)
 check('Cabin load after doubling',2*(1/3),2/3)
 check('Gross receipts at literary break-even',1/.85,1.17647,.000005)
 check('Net at 15% growth',.85*1.15,.9775)
 # Chs. 12 and 13
 for loc,delta in [(50,40),(100,-10),(150,-60)]:check('Dollars per ton vs '+str(loc),90-loc,delta)
 check('Single loan due',100+15,115)
 for rate,receipts in [(1,1_200_000),(.5,900_000)]:check('One year gross receipts, '+str(rate),1_000_000*.60*(1+rate),receipts)
 for rate,pv in [(.05,9523.81),(.12,8928.57)]:check('One year PV at '+str(rate),10_000/(1+rate),pv,.005)
 check('Real yield at matching inflation',1.05/1.05-1,0)
 check('Annual payments',772*12,9264)
 check('Payout ratio',772*12/100_000*100,9.264)
 check('Three years',772*36,27792)
 check('Thirty years',772*360,277920)
 check('Underwriting gap',9000-10000,-1000)
 check('Investment return dollars',12000-9000,3000)
 check('After claim before expenses',12000-10000,2000)
 for n,c,v in [(10000,1000,.1),(5000,1000,.2),(100000,10000,.1)]:check('Loss per exposure, frequency 1/'+str(n),c/n,v)
 # Chs. 16, 18 and 20
 check('Fixed payment, halved income',1/.5,2)
 check('Wage upper bound in illustration',50_000-10_000,40_000)
 check('Real gross growth before tax',2_000_000/2-1_000_000,0)
 check('US chairs per set',500/200,2.5)
 check('Canadian chairs per set',450/100,4.5)
 check('Chairs released per additional set',450/100-500/200,2)
 check('Initial chairs',200*(500+450),190_000)
 check('Initial sets',300*(200+100),90_000)
 check('Final chairs',500*450,225_000)
 check('Final sets',500*200,100_000)
def rasmusen():
 from math import log
 check('Entry after noncredible fight', 100/2-10, 40)
 check('Posterior A after Large',.7/(.7+.1),.875)
 check('Risk sharing promoted',100-50,50)
 check('Risk sharing dismissed',0+50,50)
 # Symbolic examples are checked at several interior parameters.
 for C,F in [(.1,2),(1.5,4),(3.9,100)]:
  check('Agency indifference at C/4',4*(1-C/4),4-C)
  check('Suspect indifference at 1/F',F/F,1)
  assert 4-C/F>4-C
 check('Broadway investor residual',.5*(-100)+.5*500-100,100)
 check('Lucky Executive gap',10/(.9-.5),25)
 check('Work utility',.9*25-10,12.5)
 check('Shirk utility',.5*25,12.5)
 check('Firm with effort',.9*(400-25),337.5)
 check('Firm flat pay',.5*400-5,195)
 for rate,price in [(.5,6),(.75,9),(.6*.5+.4*.75,7.2)]:check('Premium at '+str(rate),rate*12,price)
 check('Loss if safer leave',9-7.2,1.8)
 lo,hi=0.,6.
 for _ in range(80):
  x=(lo+hi)/2
  if (12-x)*x**3<81:lo=x
  else:hi=x
 check('Problem 9.1 exact indifference',.25*log(12-x)+.75*log(x),log(3))
 check('Premium at partial boundary',x,2.00889,.000005)
 check('Indemnity at partial boundary',2*x,4.01779,.000005)
 check('Mistake if quoted premium treated as exact',(12-2.01)*2.01**3,81.12480399)
 assert .25*log(12-2.01)+.75*log(2.01)>log(3.)
 check('Mean quality offered', (3_000+2_000)/2,2_500)
 check('Lemons III bid',1.2*2_500,3_000)
 check('Lemons IV reservation',.85*2_000,1_700)
 check('Probability of 5000+ at 6000', (6000-5000)/(6000-2000),.25)
 for r,c,F in [(.03,1,15),(.12,2,60),(.25,6,120)]:
  p=(1+r)*c
  q=F/c
  check('Quality boundary',q*p/(1+r),q*(p-c)/r)
  check('Entry at bound',q*(p-c)/r,F)
  for T in [1,3,50]:check('End payment truncation',sum(q/(1+r)**j for j in range(1,T+1)),q/r*(1-(1+r)**(-T)))
 check('Repay',15+12-12-5,10)
 check('Surrender',15-5,10)
 check('Settle',8+12-8,12)
 for value,profit in [(12,1),(7,-4),(8,-3)]:check('Lender recovers '+str(value),value-11,profit)
 check('Forecast effort multiplier',(90-60)/(80-70),3)
 for reports,net in [(70,10),(50,-10),(80,20)]:check('Streetlight if built, others '+str(reports),40-(100-reports),net)
 check('Streetlight revenue',5*100-4*110,60)
 check('Streetlight funding gap',100-60,40)
 check('Low educated',5.5-8/2,1.5)
 check('High educated',5.5-8/5.5,4.05,.005)
 check('Pooled wage',(2+5.5)/2,3.75)
 check('Low at cutoff',5.5-8*.875/2,2)
 check('High at cutoff',5.5-8*.875/5.5,4.23,.005)
 check('Pooled at 90% high',.9*5.5+.1*2,5.15)
 check('Bargaining buyer waiting',.9*(150-100),45)
 check('Bargaining buyer accepting',150-105,45)
 check('Bargaining seller',.5*(105+.9*100),97.5)
 check('Bargaining threshold',150*(1-1/3),100)
 q=60/(5/4)
 z=60-q/2
 pz=60-(q+z)/2
 pq=60-q/2+pz
 for label,a,b in [('q1',q,48),('q2',z,36),('p1',pq,54),('p2',pz,18),('sales',q*pq+z*pz,3240),('rent',2*60*30,3600),('commit',60*60,3600)]:check('Durables '+label,a,b)
 check('Brydox net value',31-8,23)
 assert 20<23<27
 for vals,probs,forecast in [([30,20,5],[.2,.6,.2],19),([20,5],[.75,.25],16.25)]:
  check('Table 14.4 forecast',sum(a*b for a,b in zip(vals,probs)),forecast)
  err=lambda p:sum(abs(a-p)*b for a,b in zip(vals,probs))
  check('Median minimizes absolute error',min(vals,key=err),20)
  assert err(20)<err(forecast)
 check('Figure A.5(a) change in mass',.1-.3-.1+.2,-.1)
 check('Figure A.5(c) change in mass',.2-.3+.1,0)
 check('Figure A.5(c) change in mean',.2*3-.3*4+.1*6,0)
 check('Hidden care C3 profit',6-.5*8,2)
 check('C3 theft wealth',8-6,2)
 check('Deductible',12-4,8)
 check('Proportional share',12*(1-1/3),8)
def brealey_first():
 check('Fisher future gain',121000-100000*1.10,11000)
 check('Fisher present gain',121000/1.1-100000,10000)
 ann=lambda r,n:(1-(1+r)**(-n))/r
 pmt=250000/ann(.12,30)
 check('Mortgage annual payment',pmt,31036,.5)
 check('Interest',250000*.12,30000)
 check('First amortization',pmt-.12*250000,1036,.5)
 check('Monthly APR effective',100*(1.01**12-1),12.68,.005)
 for coupon,duration in [(90,5.47),(30,6.15)]:
  pv=[(coupon+(1000 if i==7 else 0))/1.04**i for i in range(1,8)]
  m=sum((i+1)*a for i,a in enumerate(pv))/sum(pv)/1.04
  check('Modified duration, coupon '+str(coupon),m,duration,.006)
 check('Indexed coupon',30*1.10,33)
 check('Reeby earnings growth',.70*.15,.105)
 from itertools import product
 for budget,same_site,best in [(10,False,28),(9,False,18),(10,True,18)]:
  val=max(18*a+16*b+12*c for a,b,c in product((0,1),repeat=3) if 8*a+5*b+5*c<=budget and not(same_site and b and c))
  check('Best package '+str((budget,same_site)),val,best)
 eac=500000/ann(.06,5)
 check('Five-year annual cost',eac,118700,50)
 check('PV year four',eac/(1.06**4),94000,100)
 check('Figure 8.5 beta times rounded historic premium',1.55*11.9,18.5,.06)
 check('Table 9.3 year fifteen discount penalty',100*(1-(1.12/1.22)**15),72,.5)
 check('Self-test 9.2 using exact market ratios',4/3+9*2/3,7.33,.005)
 check('Self-test using displayed weights',4*.33+9*.67,7.35)
 check('Pretest downside',2.02-2.50,-.48)
 check('Gross repair gain',.10*2.50,.25)
 check('Net repair gain',.10*2.50-.10,.15)
 check('Cancellation-only gain',.10*.48,.048)
 assert .10*.48<.10
 check('Sale payoff',1.50+17,18.50)
 check('Weak-state gain',18.50-16,2.5)
 check('Strong-state cost',24-22.5,1.5)
 for terminal,npv,eps in [(134,1,.5),(120,-4.58,.005)]:
  check('Retail NPV terminal '+str(terminal),-100+8*ann(.10,10)+terminal/(1.1**10),npv,eps)
 for period,rent in [(5,7.88),(6,8.11)]:check('Rent year '+str(period),7*(1.03**(period-1)),rent,.005)
 check('Founder gain at equal priority',1_000_000-100_000,900_000)
 check('Company net',500_000*(80-5.60)-455555,36744445)
 check('Selling holders net',400_000*(80-5.60)-364445,29395555)
 check('Prospectus reconciliation',36_744_445+29_395_555+5_040_000+820000,900_000*80)
 check('Claxton lease proceeds',10-.95,9.05)
 lo,hi=.01,.3
 for _ in range(80):
  i=(lo+hi)/2
  if .95*ann(i,19)>9.05:lo=i
  else:hi=i
 check('Lease implied annual rate',100*i,8.11,.005)
 check('Lease equivalent loan',.95*ann(i,19),9.05)
 check('Leverage residual return',15+(15-10)*.4,17)
 check('Safe project value',15-10,5)
 check('Safe credit gain',35-27,8)
 check('Safe equity gain net',15-(35-27)-10,-3)
 check('Risky firm value',30-2,28)
 check('Risky bond value',27-5,22)
 check('Risky equity',28-22,6)
 check('Risky owner gain',6-3,3)
 check('Subsidized debt service',100000*(1+.05*(1-.21)),103950)
 check('Ordinary borrowing after tax',.13*(1-.21),.1027)
 check('Equivalent one-year loan',103950/1.1027,94269,.5)
 check('Subsidy',100000-103950/1.1027,5731,.5)
def brealey_last():
 from math import erf,log,sqrt
 check('Ch 9 Jones family first-year net if successful',75*365*(100-20),2190000)
 check('Ch 9 Jones family net in expectation',.70*75*365*(100-20),1533000)
 check('Ch 16 mortgage proceeds',.8*10,8)
 for stock in (0,1600,1830,2000):
  put=max(1830-stock,0);call=max(stock-1830,0)
  check('Ch 21 protective alternative, stock '+str(stock),stock+put,call+1830)
  check('Ch 21 minimum benefit',call+1830,max(stock,1830))
 check('Ch 21 immediate call payout',max(22-25,0),0)
 norm=lambda x:(1+erf(x/sqrt(2)))/2
 results=[]
 for vol,v,targ1,targ2,total in [(.24,5.26,.3955,-.1411,526000),(.36,7.40,.4873,-.3177,740000)]:
  K=25/(1.04**5);sv=vol*sqrt(5)
  d1=log(22/K)/sv+sv/2; d2=d1-sv
  price=22*norm(d1)-K*norm(d2)
  check('Ch 22 d1',d1,targ1,.00005);check('Ch 22 d2',d2,targ2,.00005)
  check('Ch 22 grant per option',price,v,.005)
  results.append(round(price,2)*100000)
  check('Ch 22 tabulated grant',results[-1],total,.01)
 check('Ch 22 grant spread using tabulated values',results[1]-results[0],214000,.01)
 check('Ch 22 deposit participation',5/(.10*100),.50)
 check('Ch 23 crusher with exit',4.8+.69,5.49)
 assert 4.8<5.2<4.8+.69
 check('Ch 23 wait alternative',.343*80/1.05,26.1,.05)
 check('Ch 23 proceed today',200-170,30)
 check('Ch 23 modular capacity',3*50000,150000)
 for recovery,rate,mean,price,prom in [(500,.05,940,895,17.3),(500,.08,940,870,20.7),(0,.08,840,778,35.0)]:
  check('Ch 24 expected receipt',.8*1050+.2*recovery,mean)
  check('Ch 24 price',mean/(1+rate),price,.5)
  check('Ch 24 promised yield with rounded price',100*(1050/price-1),prom,.05)
 check('Ch 25 one year discount borrowing',100*5/95,5.26,.005)
 check('Ch 25 last convertible quote',110*9*1.05,1039.5)
 check('Ch 25 premium over face',110*10-1000,100)
 check('Ch 25 premium over quote',110*10-110*9*1.05,60.5)
 # Lease and bond at 10%, no default, end-of-year payments.
 def amounts(payments,rate):
  pv=sum(pay/(1+rate)**t for t,pay in enumerate(payments,1))
  weighted=sum(t*pay/(1+rate)**t for t,pay in enumerate(payments,1))
  return pv,weighted,weighted/pv
 for name,pays,target in [('Potterton lease',[2]*20,7.50808),('Potterton bond',[1.7]*11+[18.7],7.49506)]:
  v,w,dur=amounts(pays,.1)
  check('Ch 27 '+name+' PV (million)',v,17,.05)
  check('Ch 27 '+name+' duration',dur,target,.000005)
 # Table 27.6 actual payments, as printed, omitting the repeated discounted entries.
 payments=[10020000,9009500,8522000,8434500,7858500,7794000,7729500,7639500,6440500,6330000,6242500,6205000,5775500,5600700,5432000,5140000,4234900,4123000,3890000,3500600,3400500,3340600]
 check('Table 27.6 2040 discount',payments[14]/1.05**15,2612885,.5)
 check('Table 27.6 2040 weighted',15*payments[14]/1.05**15,39193273,.5)
 check('Table 27.6 2041 discount',payments[15]/1.05**16,2354693,.5)
 check('Table 27.6 2041 weighted',16*payments[15]/1.05**16,37675092,.5)
 v,w,dur=amounts(payments,.05)
 check('Table 27.6 PV',v,89436787,.5)
 check('Table 27.6 weighted',w,703991694,.5)
 check('Table 27.6 duration',dur,7.87,.005)
 v,w,dur=amounts(payments[1:],.04)
 check('Madison after paying 2026 PV',v/1e6,90.42,.005)
 check('Madison after paying 2026 duration',dur,7.98,.005)
 check('Madison matched duration',w/78000000,9.25,.005)
 check('Madison matched duration rounded inputs',90.42*7.98/78,9.25,.005)
 check('Madison sensitivity',w/78000000*78000000/1.04,v*dur/1.04,.0001)
 assert v>78000000
 check('Self-test 28.6 rurs at inception',121000/1.1**2,100000)
 check('Self-test 28.6 NPV from spot',(-90000+121000/1.1**2)/2,5000)
 fwd=2*(1.1/1.05)**2
 check('Self-test 28.6 NPV from two-year forward',-90000/2+121000/fwd/1.05**2,5000)
 for amount,ratio in [(0,1.2),(.5,1.4)]:
  check('Ch 29 current ratio',(1.2-amount)/(1-amount),ratio);check('Ch 29 working capital',1.2-amount-(1-amount),.2)
 check('Ch 30 no outside funds (%)',100*.4*.179*427/517,5.9,.05)
 check('Ch 30 fixed leverage (%)',100*.4*.1815,7.26)
 balance=30.4
 for change,end,need in [(-141,-110.6,135.6),(-72.6,-183.2,208.2),(120,-63.2,88.2),(170.3,107.1,-82.1)]:
  balance+=change
  check('Ch 30 ending cash',balance,end)
  check('Ch 30 cumulative gap',25-balance,need)
 for line,q1,q2 in [(100,10.6,86.73),(80,30.6,107.23)]:
  check('Ch 30 Q1 deferral',135.6-25-line,q1)
  check('Ch 30 Q2 residual',72.6+.025*line+1.05*q1+.02*25,q2)
 check('Ch 30 deferral gap',107.23-100,7.23)
 check('Ch 30 closing cash with both caps fixed',25-(107.23-100),17.77)
 check('Ch 31 collection date',59+45,104)
 check('Ch 31 reported cash cycle',59+45-39,65)
 check('Table 31.2 payables days',682/(5464/365),45.56,.005)
 check('Table 31.2 recomputed days',879/(5464/365)+764/(6133/365)-682/(5464/365),58.63,.005)
 check('Ch 31 annual 20-day rolling cost',100*((100/98)**(365/20)-1),44.6,.05)
 for cost,limit in [(1000,5/6),(1080,.90)]:check('Ch 31 standalone credit threshold',cost/1200,limit)
 check('Ch 31 first order',.8*1200-1000,-40)
 check('Ch 31 second order',.95*1200-1000,140)
 check('Ch 32 new shares',100000*20/40,50000)
 check('Ch 32 acquisition EPS',400000/150000,2.67,.005)
 check('Ch 32 multiple',40/(400000/150000),15)
 check('Ch 32 total value before',100000*(40+20),6000000)
 check('Ch 32 total value after',150000*40,6000000)
 check('Ch 32 premium cash paid',65-50,15)
 check('Ch 32 benefit to buyer',25-(65-50),10)
 check('Self-test 32.5 exact fraction',275/3-50,41.67,.005)


if __name__ == '__main__':
    sowell()
    rasmusen()
    brealey_first()
    brealey_last()
