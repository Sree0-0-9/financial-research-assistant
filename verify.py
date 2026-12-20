from research import fetch, analyse, answer
data=fetch()
assert len(data)==8
items=analyse(data)
assert len(items)==8
assert '-5.0 percentage points' in answer('Koru margin',items)
assert '[K01, K02, K03, K04]' in answer('Koru margin',items)
assert '+3.0 percentage points' in answer('Tide gross margin',items)
assert 'No matching' in answer('Tide dividend',items)
assert 'No matching' in answer('Koru sales in 2027',items)
assert 'Koru Parcel / Gross margin' not in analyse([r for r in data if r[0]!='K04'])
assert 'Tide Timber / Gross margin' not in analyse([r if r[0]!='T03' else (*r[:4],0) for r in data])
assert 'Tide Timber' not in answer('Koru cost',items)
assert answer('Koru revenue',items,lambda q,x:['Koru Parcel / Revenue'])==answer('Koru sales',items)
for fn in [lambda:analyse(data+data),lambda:answer('Koru revenue',items,lambda q,x:['Made up label'])]:
    try:fn()
    except ValueError:pass
    else:raise AssertionError('unsafe input accepted')
print('PASS: complete panel, rates, citations, unavailable periods, missing and invalid facts, selector guardrails')
