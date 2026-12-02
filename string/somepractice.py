letter = '''Dear<|NAME|>
YOU ARE SELECTED!
<|DATE|>'''
print(letter.replace("<|NAME|>","PROGRAMMER").replace("<|DATE|>","20 AUG 2028"))
