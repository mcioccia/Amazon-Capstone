"""AI-assisted educational model. Not investment advice. USD millions throughout."""
from __future__ import annotations
import copy
import datetime as dt
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTICE = 'AI-assisted coursework draft. Educational purposes only; not investment advice.'

def load():
    return json.loads((ROOT / 'data' / 'amazon-inputs.json').read_text(encoding='utf-8'))

def npv(flows, rate, times):
    if len(flows) != len(times):
        raise ValueError('Each cash flow must have exactly one discount time.')
    if rate <= -1:
        raise ValueError('Discount rate must exceed -100%.')
    return sum(c / (1 + rate)**t for c, t in zip(flows, times))

def opening(h):
    return {
        'cash':h['cash'], 'securities':h['securities'], 'inventory':h['inventory'],
        'receivables':h['receivables'], 'ppe':h['ppe'], 'rou':h['rou'],
        'goodwill':h['goodwill'], 'other_assets':h['other_assets'],
        'trade_payables':h['payables']-h['capex_payable'], 'capex_payable':h['capex_payable'],
        'operating_accruals':h['accruals']-h['current_debt']-h['current_leases']-h['short_debt']-h['current_financing'],
        'unearned':h['unearned'], 'operating_leases':h['operating_leases'],
        'debt':h['long_debt']+h['current_debt']+h['short_debt'],
        'finance_leases':h['finance_leases'], 'financing_obligations':h['financing_obligations'],
        'other_liabilities':h['other_liabilities']-(h['financing_obligations']-h['current_financing']),
        'equity':h['equity']
    }

ASSETS = ['cash','securities','inventory','receivables','ppe','rou','goodwill','other_assets']
LIABS = ['trade_payables','capex_payable','operating_accruals','unearned','operating_leases','debt','finance_leases','financing_obligations','other_liabilities']

def balance(b):
    return sum(b[k] for k in ASSETS)-sum(b[k] for k in LIABS)-b['equity']

def nwc(b):
    return b['inventory']+b['receivables']-b['trade_payables']-b['operating_accruals']-b['unearned']

def calculate(overrides=None, data=None, break_cash=False, allow_outside=False):
    d=copy.deepcopy(data or load()); h=d['history']; a=d['assumptions']
    if overrides:
        for k,v in overrides.items():
            if k not in d['controls']: raise ValueError('Unknown control: '+k)
            if isinstance(v,bool) or not isinstance(v,(float,int)) or not math.isfinite(v): raise ValueError('Input must be a finite number: '+k)
            c=d['controls'][k]
            if not allow_outside and not c['min']<=v<=c['max']: raise ValueError('Outside permitted range: '+k)
            a[k]=v
    b=opening(h); initial=copy.deepcopy(b); prev_rev=h['revenue']; seg_rev=h['segment_sales'].copy()
    checks=[{'name':'Historical balance sheet matches filing','residual':balance(b),'passed':abs(balance(b))<.01},
            {'name':'Historical assets match filing','residual':sum(b[k] for k in ASSETS)-h['total_assets'],'passed':abs(sum(b[k] for k in ASSETS)-h['total_assets'])<.01},
            {'name':'Segment revenue reconciles','residual':sum(seg_rev)-h['revenue'],'passed':sum(seg_rev)==h['revenue']},
            {'name':'Segment EBIT reconciles','residual':sum(h['segment_ebit'])-h['ebit'],'passed':sum(h['segment_ebit'])==h['ebit']}]
    records=[]; vintages=[]; additional_debt=0
    for i,year in enumerate(range(2026,2031)):
        old=copy.deepcopy(b)
        growths=[a['retail_growth']-i*.005,a['international_growth']-i*.005,a['aws_growth']-i*.02]
        seg_rev=[r*(1+g) for r,g in zip(seg_rev,growths)]; rev=sum(seg_rev)
        capex=a['capex_2026']*a['capex_path'][i]
        # Capacity scales after 2026 with AWS revenue relative to the reference growth path.
        reference_aws=h['segment_sales'][2]
        for j in range(i+1): reference_aws*=1+d['reference_aws_growth']-j*.02
        if i: capex*= (seg_rev[2]/reference_aws)**a['capacity_elasticity']
        lease_add=a['finance_lease_additions']*(rev/h['revenue'])
        investment=capex+lease_add
        life=a['asset_life']; old_da=h['ppe_da']*a['legacy_da_decay']**i
        da=old_da
        for vintage_year,amount in vintages+[(i,investment)]:
            age=i-vintage_year
            # Half-year convention, with final half-year retirement at the chosen life.
            fraction=.5 if age in (0,life) else (1 if 0<age<life else 0)
            da+=amount/life*fraction
        da=min(da,old['ppe']+investment); vintages.append((i,investment))
        # Pre-PPE-depreciation margins retain SBC, content and operating-lease expense.
        margins=[a['na_predep_margin']+i*.002,a['intl_predep_margin']+i*.002,a['aws_predep_margin']]
        predep=[r*m for r,m in zip(seg_rev,margins)]
        ebit=sum(predep)-da
        sbc=rev*a['sbc_ratio']
        interest=old['debt']*a['debt_cost']+old['finance_leases']*.034+old['financing_obligations']*.029
        interest_income=0 # Excluded cash/investment income; no double count in enterprise value.
        pretax=ebit-interest+interest_income
        taxes=max(pretax,0)*a['tax_rate']; ni=pretax-taxes
        for field in ('inventory','receivables','trade_payables','operating_accruals','unearned'):
            b[field]=initial[field]*rev/h['revenue']
        change_nwc=nwc(b)-nwc(old)
        # Operating rent expense equals payment; new ROU additions offset amortization.
        lease_growth=old['operating_leases']*(rev/prev_rev-1)
        b['operating_leases']+=lease_growth; b['rou']+=lease_growth
        b['ppe']=old['ppe']+investment-da
        cfo=ni+da+sbc-change_nwc
        maturity=a['debt_maturities'][i]
        lease_principal=min(old['finance_leases'],a['finance_lease_principal'])
        obligation_principal=min(old['financing_obligations'],a['financing_principal'])
        cfi=-capex
        before_funding=old['cash']+cfo+cfi-maturity-lease_principal-obligation_principal
        borrowing=max(0,a['cash_floor']-before_funding)
        additional_debt+=borrowing
        cff=borrowing-maturity-lease_principal-obligation_principal
        b['cash']=old['cash']+cfo+cfi+cff
        b['debt']=old['debt']+borrowing-maturity
        b['finance_leases']=old['finance_leases']+lease_add-lease_principal
        b['financing_obligations']=old['financing_obligations']-obligation_principal
        b['equity']=old['equity']+ni+sbc
        if break_cash and i==0: b['cash']+=1000
        # Keep stock compensation as an economic cost: do not add it back to FCFF.
        nopat=ebit-max(ebit,0)*a['tax_rate']
        fcff=nopat+da-investment-change_nwc
        fcff_from_cfo=cfo+interest-(max(ebit,0)*a['tax_rate']-taxes)-sbc-investment
        for name,res in [('Balance sheet',balance(b)),('Cash flow to cash',b['cash']-old['cash']-cfo-cfi-cff),('FCFF to CFO bridge',fcff-fcff_from_cfo)]:
            checks.append({'name':str(year)+' '+name,'residual':res,'passed':abs(res)<.01})
        checks.append({'name':str(year)+' funding ceiling','residual':max(0,additional_debt-a['borrowing_ceiling']),'passed':additional_debt<=a['borrowing_ceiling']})
        checks.append({'name':str(year)+' nonnegative asset and cash-cost balances','residual':None,'passed':min(b[k] for k in ASSETS)>=0 and rev-sum(predep)-sbc>=0})
        records.append({'year':year,'revenue':rev,'segment_sales':seg_rev.copy(),'segment_predep_income':predep,
          'predep_income':sum(predep),'depreciation':da,'ebit':ebit,'interest':interest,'pretax':pretax,'taxes':taxes,'net_income':ni,
          'sbc':sbc,'capex':capex,'finance_lease_additions':lease_add,'investment':investment,'change_nwc':change_nwc,
          'nopat':nopat,'fcff':fcff,'cfo':cfo,'cfi':cfi,'cff':cff,'borrowing':borrowing,'debt_repaid':maturity,
          'lease_principal':lease_principal,'financing_principal':obligation_principal,'balance_sheet':copy.deepcopy(b)})
        prev_rev=rev
    if not all(c['passed'] for c in checks):
        return {'valid':False,'checks':checks,'years':records,'assumptions':a,'value':None,'notice':NOTICE}
    return {'valid':True,'notice':NOTICE,'assumptions':a,
            'opening_balance_sheet':initial,'years':records,'checks':checks,
            'value':None,'scope':'Operating scenario only; no valuation computed.'}
