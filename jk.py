gh={}
gh={1:'apple', 2:'banana'}
gh={'name':'yoyo', 1:[2,4,3]}
gh={'name':'yoy', 'age':1}
print("name is",gh['name'])
print("age is",gh.get('age'))
gh['age']=27
print(gh)
gh['address']='downtown'
gh.pop('age')
print(gh)
print("address", gh.get('address'))
gh.clear()
print(gh)