# filter_clli.py
# returns only clli codes located in Florida or California
clli_names = ['flxa99443oc', 'gaxb32443oc', 'caxo99323oc', 'flxa11443ds']
print(list(filter(lambda x: x[0].upper() in 'FC', clli_names)))
