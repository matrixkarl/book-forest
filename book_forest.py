# dictionary will contain 
'''
book title: 1984
book author: George Orwell
word: silhoutte
definition: the outline of a person or object 

'''
'''
wordy_collector = {
    "book title": None,
    "book author": None,
    "book word": None,
    "word definition": None
}
'''

import json 

# pathlib lets us work with files and folders and Path is a class that represents the location of a file or folder
from pathlib import Path

# create a function to load data
def load_data(file):
    if file.exists():
        with open(file, 'r') as f:
            return json.load(f)
    else:
        return {}


# create function to save data
def save_data(word_collector, file):
    with open(file, mode='w') as f:
        json.dump(word_collector, f)

# create an object or an instance of the Path class, but it does not create the file itself or open a file 
file = Path('wordy_collector.json')

# check if the file exists
wordy_collector = load_data(file)

menu_choice = ''
while menu_choice != '6':
    # resest choice
    choice = ''

    # create a menu choice
    print('\n')
    print("1. Add books and vocabulary")
    print("2. Search vocabulary")
    print("3. View saved books")
    print("4. Edit vocabulary")
    print("5. Delete vocabulary")
    print("6. Exit")

    menu_choice = input("\nSelect an option: ")

    # branch off depending on choice. option 1
    # add books and vocabulary
    if menu_choice == '1':

        while choice != 'n':
            # acquire the book name
            # the strip strips whitespace like if the user entered  ' george' notice the space in front so .strip would go like 'george'
            # title capitalizes the beginning of each word such as 'George Orwell'
            book_name = input('Enter your book name: ').strip().title()

            # add to dictionary
            # check if the key is in there first
            if book_name not in wordy_collector:
                wordy_collector[book_name] = {}
                print('successfully added')

            word_choice = ''

            while word_choice != 'n':
                # acquire the word
                book_word = input('\nEnter the word: ').strip().title()

                # acquire the definition
                word_definition = input('\nEnter your definition of the word or copy and paste from the web: ').strip()

                # add to dictionary
                wordy_collector[book_name][book_word] = word_definition

                print('successfully added\n')

                word_choice = input('add more words?\ny for yes n for no:').lower()

                # save data
                save_data(wordy_collector, file)
                
            choice = input('would you like to add another book?\ny for yes n for no: ').lower()

    # option 2: Search for vocabulary
    elif menu_choice == '2':
        search_word = input('Which word do you want to search for? ').strip().title()

        # assume the word has not been found
        found = False

        for book, word_def in wordy_collector.items():
            if search_word in word_def:
                # word was found
                found = True
                print(f'book:{book}, word defintion: {word_def[search_word]}')

        # word was not found 
        if found == False:
            print('Word not found')

    # option 3: view the saved books and vocabulary
    elif menu_choice == '3':
        print('--- Saved Books and Vocabulary ---')

        # check if the dictionary is empty
        if len(wordy_collector) == 0:
            print('No books saved yet.')
        else:
            for book_name, vocab_words in wordy_collector.items():
                print(f'\n{book_name}')

                for word, def_word in vocab_words.items():
                    print(f'\t{word}: {def_word}')

    # option 4: editing vocabulary
    elif menu_choice == '4':
        print('\n')
        # the methods at the end of the strings ensure that no matter the outputs such as 'animal farm' is still identitcal to the data stored in the dictionary 'Animal Farm'
        book_search = input('Which book? ').strip().title()

        # hashing being used
        # check if the book exists in the dictionary
        if book_search in wordy_collector:
            which_word = input('Which word? ').strip().title()

            # check if the word exists in within the book
            if which_word in wordy_collector[book_search]:
                # if the check is true then display the current definition
                print(f'Current definition: {wordy_collector[book_search][which_word]}')

                # collect the new word
                new_def = input('Enter new definition: ')

                # update the definition
                wordy_collector[book_search][which_word] = new_def

                # save the data 
                save_data(wordy_collector, file)

                print('\nDefinition successfully updated!')
            else:
                print('Word does not exist!')
        else:
            print('Book does not exist!')

    # option 5: deleting vocabulary
    elif menu_choice == '5':
        which_book = input('Which book? ').strip().title()

        # check if book exists 
        if which_book in wordy_collector:

            # ask for the word 
            what_word = input('Which word? ').strip().title()

            # check if the word exists
            if what_word in wordy_collector[which_book]:
                # delete the entry 
                # this will delete the word along with the assciated definition
                del wordy_collector[which_book][what_word]

                # save the data
                save_data(wordy_collector, file)

                print('\nWord successfully deleted!')
            else:
                print('Word does not exist!')
        else:
            print('Book does not exist!')

print(wordy_collector)

