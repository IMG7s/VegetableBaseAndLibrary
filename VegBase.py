
all_vegetables=input('Please vegetable \n').split(', ')
all_vegetables=[i.lower() for i in all_vegetables]

count_uniqe_let = []
for i in all_vegetables:
	count_uniqe_let.append(len(set(_ for _ in i)))



vegetable_with_max_oLetter=''
for i in all_vegetables:
	if i.count('o')>vegetable_with_max_oLetter.count('o'): vegetable_with_max_oLetter=i



al='aeiouyo'
dictonary={}
for vegetable in set(all_vegetables):
	vowels=0
	for i in vegetable:
		if i in al: vowels+=1
	dictonary[vegetable] = vowels

max_vowels_word = max(dictonary, key=dictonary.get)




average_length = sum(len(veg) for veg in all_vegetables) / len(all_vegetables)
longer_than_average = [veg for veg in all_vegetables if len(veg) > average_length]




vegetables_tuple_reversed = tuple(reversed(all_vegetables))



filtered_vegetables = [veg for veg in all_vegetables if veg[0]==('c') or veg[0]==('k')]

if filtered_vegetables:
    print("Овощи, начинающиеся на 'c' или 'k':", filtered_vegetables)
else:
    print("Нет таких овощей.")




N=int(input('N: '))
tenLetters=[veg for veg in all_vegetables if len(veg)>10]