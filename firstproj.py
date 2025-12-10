sentenct=input("please enter sentence")
fsentenct=sentenct
#Number of characters/Number of words/Number of vowels/Number of uppercase letters/Number of lowercase letters
vowls=["a", "e", "i", "o", "u"]
uppperl=[]
lowerl=[]
words=[]
vowlsfull=[]
charchterl=[]

def sentencechecker(fsentenct):

    for i in fsentenct:
        print(i)
        charchterl.append(i)
        if i in vowls:
            vowlsfull.append(i)
        if i.isupper()==True:
            uppperl.append(i)
        if i.islower()==True:
            lowerl.append(i)
        
    
    totalwords=list(sentenct)
    
    
    finalanswer=f"total vowls" ,{len(vowls)},"total upper" ,{len(uppperl)},"total lower" ,{len(lowerl)},"total words" ,{len(totalwords)},"total charchter" ,{len(charchterl)}
    
    return finalanswer





print(sentencechecker(fsentenct))