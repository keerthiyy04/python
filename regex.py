##regular expression

#match
import re
a="hello world"
b=re.match("hello",a)
print(b)

#search()

import re
a="my favourite number is 5,number"
b=re.search("number",a)
print(b)

#find all()
#find all the occurences of"e"

import re
a="my favourite number is 5,number"
b=re.findall("e",a)
print(b)

#split()
#split the word at a string

import re
a="my name,is anu"
b=re.split("name",a)
print(b)

#sub()
##replace a word in string

import re
a="my name is anu,my age is 21"
b=re.sub("anu","ammu",a)
print(b)