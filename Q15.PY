print("Gagan jha")
print("E.no.-03217702024")
print()

keys = [1, 2, 3]
values = ['a', 'b', 'c']
d = dict(zip(keys, values))
d[2] = 'z'
s = "hello world"
count = {ch: s.count(ch) for ch in set(s)}
d1 = {'A':10,'B':20}
d2 = {'C':30}
d1.update(d2)
sample = {'A':10,'B':20,'C':15}
print(max(sample, key=sample.get))
sample.pop('Z', None)
print('B' in sample)
t = (('a',1),('b',2))
print(dict(t))
person = {'name':'John','age':20,'subject':'Python'}
person['age']+=2
person['email']='john@example.com'
person.pop('email',None)
person.popitem()
person.pop('age',None)
person.clear()
print(person)
