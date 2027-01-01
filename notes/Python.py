#type %python3 --version in terminal to check installation/version
#.py(at end of file name) extension to save as python file 
#VS code is a translator(Compiler/interpreter) which is converting python[Open source(free) portable(don't depend upon the characteristics of a specific system) High level programming(process of creating a programs(set of instructions that computer follows in order to perform a particular task)) language] code in machine[Binary(0/1)] language
#Django for web dev
# Case sensetive language(A is not equal to a)
#Single line Comment(inclusion of short descriptions along with the code to increase its readability which is ignored(not be executed) by compiler) {Shortcut for comment/uncomment selected code:- ctrl +/}
"""Multiline
Comment"""
"""Python character set
Letters - A to Z, a to z
Digits - 0 to 9
Special Symbols - + - * / etc.
Whitespaces - Blank Space, tab, carriage return, newline, formfeed
Other characters - Python can process all ASCII and Unicode characters as part of data or literals
"""

#Variables(name given to memory location)
"""identifiers
can be combination of upper/lowercase letters,digits or underscore(_){but not special symbols like !,#,@.%,$ etc.}
cannot start with digit
Keywords(reserved words){and,or,else,in,return,as,except,is True,False,None,assert,finally,lambda,try,break,nonlocal,with,class,for,while,continue,from,not,yield,def,global,del,if,elif,pass,import,raise} cannot be used for identifiers
can be of any length
should be short,simple and meaningful for syntax"""
#implicit language(No need to specify type of variables)

#Operators(special symbols(=,+,- etc.), combinations of symbols, or keywords that designate some type of computation) types:
#operands(he values on which the operator operates)

#1 Assignment:={assigns from right to left},+=,-=,*=,/=,**=,%=,//=
#types of Data types
#i)string[datatype that stores text(sequence of characters) which is in quotes]
#{text in ""[ or in ''(or "''") as "/' can be required in text]}
Anything="anything is\npossible\t-someone"
name1=name2="Karan"#Variable or values both can be assigned to variables
print(Anything,name1,"singh")
#Expression Execution
#concatenation(combining strings *without adding extra space from itself)
age=2
greeting="Birthday"
message=2*("Happy "+greeting+" ")*age#string*integer means string repeated that many integer times

#ii)integers
age=20
age+=20#means age=age+20
age//=20

#iii)float(real number)
anyfloat=25.00

#iv)Complex
complex_num=2+3j
x=complex(2,3)

#v)Boolean(True/False)
cond1=True
cond2=False

#vi)None(Empty)
a=None

#vii)lists(built in datatype that stores set of values)
data=["ML","AI","DS",2022,True]#square bracket
list1=[90,100,95,92,98,95]
list2=["grape","banana","mango"]

#viii)tuples[paranthesis()]{built in datatype like immutable list(sequence of values)}
_tuple=()#empty tuple
tuple1=("Anything",)#, is needed for tuple with single element,otherwise could be assumed as other datatype by python
tuple2=(1,3,5,7)

#ix)Dictionary(built in data type stores values in key:value pairs)
#unordered & don't allow duplicate keys
dict={}#null dictionary
info={
    "key":"value",#values can be string,,values,list,tupple etc.
    "marks":list1,
    "name":"karan",
    "age":20,
    "learning":False,
    2024:("ML","AI","DS"),#keys can never be lists or dictionaries(as they are mutable)
    "store":{
        "question":"answer"#nested dictionary
    }
}
info["learning"]=True#mutable(changeable)[overwrite]
info["skills"]="python"#to add new

#x)sets(mutable collections of unordered elements(elements must be uniques & immutable))
#can store tuple(immutable) but not lists or dictionaries
null_set=set()#{} is for creating dictionary datatype
collection={1,2,3,3,"karan"}#repeated elements stored only once

#function(a block of code which only runs{optionally takes input & returns output} when it is called)
#for redundancy(repetitiveness) free code{convert in function for more than 2/3 times use}
def sum(o,z):#defining
    l=o+z#o are called parameters(inputs)
    return l#Unless specified[Default(None)]

#print function(built in function)
print("Any thing.")#Print as it is as string
print("as it is","as string","in quotes.")#to print output on same line with space added separate with {,}[sep=" ",end=\n(next line) in defination]
print("This is the first program\nin python language \t-For ML")#Escape sequence characters(for formating):-\n is for next line and \t for tab(default 4 spaces) as in text
print(message)

print("age:",age)
print(sum(2,3))#function calling{2,3 are called arguements}

print(x.real)  
print(x.imag)

print(data)

print(info)
print(info["marks"])
print(info["store"]["question"])

print(collection)#unordered and only unique elements

#type(built in) function(print type of variables)
def type_(x):
    print(type(x))
type_(name2)
type_(age)
type_(anyfloat)
type_(complex_num)
type_(cond1)
type_(a)
type_(data)
type_(_tuple)
type_(info)
type_(collection)

#type casting(manual){error if not transposable/changeable}
B="10"
A=int(B)
print(A)
C=float("100.0")
type_(C)
C=str(C)
type_(C)
D=ord("A")#converts characters into integers
E=int(B,16)#Integer with Base 16(10 for decimal numbers)
F=complex(A,5)#real part A + imag. part 5
G=tuple(B)
H=list(B)
I=set(B)
J=hex(A)#converts in hexadecimal string
H=oct(A)#converts in octal string
print(D)
print(E)
print(F)
print(G)
print(H)
print(I)
print(J)

#input(to accept values from user)
#string(text)[Default]
Myname=input("name:")
#integer
Myage=int(input("age:"))#could not write as Myage=input(int("age:")){error} because string "age:" could not be converted into integer
#float
score=float(input("%Score:"))
print("My name:",Myname)
print("My age:",Myage)
print("My score:",score)
type_(Myname)
type_(Myage)
type_(score)

#2 Arithmetic:+,-,*(multiply),/(division),//(dividend/integer division),%(remainder),**(to the power/^) {Precedence ()>**}
#integer output
print(100,50*3)#print only resultant as integer datatype
print(101//2)
print(25%2)
print(-25%2)
print(25%-2)#-ve output if denominator -ve
print(-25%-2)
#float[Decimal(real no.)] output
print(100/2)#type conversion(automatic)
print(25+25.0)#Output of integer and float in float[superior(higher data intake capacity)datatype]
from math import floor#import modules
print(floor(24.6))#Nearest smaller integer
print(floor(-32.6))

#**Punctuators(Tokens type)[brackets is solved first in order]
price=150
cost=100
unit_sold=100
profit=(price-cost)*unit_sold
print(profit)

#len(built in) function
def len_(x):
    print(len(x))
len_("it returns no. of characters(includes digits,special characters) in string")
len_(message)#also counts blank spaces
#lists
len_(data)#no. of elements
#sets
len_(collection)#counts only unique elements

#Indexing in string[giving position(starts from 0) to every character(and also blank spaces)]
print(message[3])
ch=message[4]#but Cannot use for modify/assignment like Anything[4]="k"
print(message[3:7])#slicing(accessing parts of a string) by string[starting index:ending index(ending index not included)]
ch=message[:len(message)]#default starting index is 0 & len(string_name)(=last index+1) is use for print till end
print(message[6:])#default ending index is len(string_name)
print(message[-8:-5])#negative index(Backward indexing from end to beginning starts from -1)

#Indexing in lists/tuple[giving position(starts from 0) to every element]
print(data[3])
data[3]=2024#mutable(Can use for modify/assignment)
print(data[3:7])#slicing(accessing parts of a list) by list[starting_index:ending_index(ending index not included)]
ch=data[:len(data)]#default starting index is 0 & len(list_name)(=last index+1) is use for print till end
print(data[6:])#default ending index is len(list_name)
print(data[-8:-5])#negative index(Backward indexing from end to beginning starts from -1)
print(tuple2[1:3])#slicing same as list

#3 Relational/comparison:==(equal to),!=(not equal to),>,<,<=,>= gives Boolean values
a=20
b=25
print(20>=20,20>20,20!=20,b>a)

#4 logical:works on Boolean values (Precedence not>and>or)
# not(interchange True and False into each other)
print(not False)
print(not 20==20)
# and(True only if both condition/values are True)
print(True and True)
print(a==b and a!=b)
print(cond1 and cond2)
print(20!=20 and False)
# or(False only if both condition/values are False) 
print(a>b or b>a)
print(cond1 or cond2)
print(20>=20 or True)
print(False or False)

#Conditional statement
age=int(input(("age:")))
if(age>=22):#Condition always will be checked
    print("Earn")#indentation{proper spacing}[use tab(default 4 spaces)]
    status=input("College completed yes/no:")
    if(status=="yes"):#nesting(statement in another statement)
        print("now")
elif(age>=18):#Condition Only checked if above all conditions is false
    print("Learn a skill")
    print("now")
elif(age>=12):
    print("Study")
    print("now")
else:#performed only if above all conditions are false
    print("Enjoy")
    print("now")

#loops(for iteration(repeat instructions))
#while loop
nums=(0,1,4,9,16,25,36,49,64,81,100)
search=int(input("search:"))
count=0#iterator initialisation
while count<=len(nums)-1:#stopping condition
    if(count%2==1):
        count+=1
        continue#terminates execution in the current iteration & continues execution of the loop with the next iteration{here it is skipping searching at odd indexes}
    if(nums[count]==search):
            print("found at position",count+1)
            break#terminate loop(come out from loop)
    else:
            print("finding")
    count+=1
else:
    print("not found at odd indexes")

#5Membership(in,not in)

#for loop(to traverse[going through each list/tupple elements])
num=(1,2,3,4,5,6,7)
for val in num:
    print(val)
str="Coder"
for char in str:
    print(char)
search=input("search:")
idx=1
for char in str:
    if(search==char):
        print("found at position",idx)
        break#if for first occurence only
    else:
        print("finding")
        idx+=1
else:#optional to use
        print("not found")#done iff loop completed 
    

#range(built in) function

#6Bitwise(&,|,^)

#7Identity(is,is not)

#Other built in functions() examples
#strings
print(Anything.endswith("one"))#return True/False according to if string ends with something
print(message.count("happy"))#returns no. of occurence
#immutable(do not change original string rather make a new copy)
print(Anything.capitalize())#capitalize first character
print(Anything.replace("some","No"))#replaces all occurences
#to change original string
Anything=Anything.capitalize()
Anything=Anything.replace("some","NO")
print(Anything)
print(Anything.find("   -"))#returns 1st index of 1st occurence
print(Anything.find("Noone"))#returns -1 if does not exist
#sets
collection.add(0)
collection.remove(3)#error if try to remove something which is not in it
null_set.clear()#empties the set
collection.pop()#removes a value randomly
print(collection.pop())#& return that
print(collection)
set1={2,3,4}
set2={0,1,2}
print(set1.union(set2))#returns unique values from both sets combined
print(set1.intersection(set2))#returnsa common values from both sets

#methods(do not return anything)
#list methods
print(data.append("karan"))#add one new element at end
print(data)
print(data.reverse)#reverses list
print(data)
print(data.insert(0,"DL"))#insert element at an index and displaces every element ahead
print(data)
print(data.remove(True))#remove first occurence
print(data)
print(data.pop())#remove element at an index[default last]
print(data)
print(list1.sort())#sort in ascending order
print(list1)
print(list1.sort(reverse=True))#sort in descending order
print(list1)
print(list2.sort())#sort in ascending order
print(list2)
print(list2.sort(reverse=True))#sort in descending order
print(list2)
#tuple methods
tuple2.index(7)#returns index of first occurrence
tuple1.count("Anything")#counts total occurrences
#dictionaries methods
print(info.keys())#return all keys
print(list[info.keys()])#type casting keys in list
len_(list(info.keys()))#total no. of keys same as print(len(info.keys()))
print(info.values())#return all values
print(info.items())#returns pairs as tuples
type_list=list(info.items())
type_list[5]
type_list[6]
print(info.get(input(":")))#better than print(info[input(":")]) because invalid key can give error(and code after that will not be executed) but in this it will give return None
dict.update({"problem":"solution","definition":"complete"})#insert specified items in dictionary
dict.update({"definition":"no further questions formed"})#overwrite on previous key
info.update(dict)#nesting a dictionary
print(info)

#*if __name__=="_main_":
import random#{}

#problems
#to check highest one between 4 numbers
w=input("1st:")
x=input("2nd:")
y=input("3rd:")
z=input("4th:")
if(w>=x and w>=y and w>=z):
    print(w)
elif(x>=y and x>=z):
    print(x)
elif(y>=z):
    print(y)
else:
    print(z)

#to check if a list is palindrome()
xlist=["r","a","c","e","c","a","r"]
copy_xlist=xlist.copy()
copy_xlist.reverse()
if(xlist==copy_xlist):
    print("palindrome")
else:
    print("not palindrome")
ylist=[]
ylist.append(input("1st:"))
ylist.append(input("2nd:"))
ylist.append(input("3rd:"))
copy_ylist=ylist.copy()
copy_ylist.reverse()
if(ylist==copy_ylist):
    print("palindrome")
else:
    print("not palindrome")