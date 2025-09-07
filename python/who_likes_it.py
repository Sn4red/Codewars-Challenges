'''
Challenge: Who likes it?

You probably know the "like" system from Facebook and other pages. People can
"like" blog posts, pictures or other items. We want to create the text that
should be displayed next to such an item.

Implement the function which takes an array containing the names of people
that like an item. It must return the display text as shown in the examples:

[]                                -->  "no one likes this"
["Peter"]                         -->  "Peter likes this"
["Jacob", "Alex"]                 -->  "Jacob and Alex like this"
["Max", "John", "Mark"]           -->  "Max, John and Mark like this"
["Alex", "Jacob", "Mark", "Max"]  -->  "Alex, Jacob and 2 others like this"

Note: For 4 or more names, the number in "and 2 others" simply increases.

Performed: 08-06-2025
'''

def likes(names):
    total = len(names)
    text = ''
    
    # * Sentence for 0 likes.
    if total == 0:
        return 'no one likes this'
    
    # * Sentence for 1 like.
    if total == 1:
        return f'{names[0]} likes this'
    
    # * Sentence for more than 1 like.
    for index, name in enumerate(names):
        # * Sentence for 3 likes.
        if total < 4:
            if index == total - 1:
                text += f'{name} '
            elif index == total - 2:
                text += f'{name} and '
            else:
                text += f'{name}, '
        # * Sentence for 4 or more likes.
        else:
            if index == 0:
                text += f'{name}, '
            elif index == 1:
                text += f'{name} and '
            else:
                text += f'{total - 2} others '

                break
    
    # * Completes the sentence.
    text += 'like this'
        
    return text
