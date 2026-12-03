class HashTable:
    def __init__(self):
        self.collection = {}
    
    def hash(self, string):
        hashed_val = 0

        for char in string: 
            hashed_val += ord(char)
        
        return hashed_val
    
    def add(self, key, value):
        hashed_value = self.hash(key)

        if hashed_value in self.collection:
            self.collection[hashed_value][key] = value
        else:
            self.collection[hashed_value] = {key: value}

    def remove(self, key):
        hashed = self.hash(key)

        if hashed in self.collection and key in self.collection[hashed]:
            del self.collection[hashed][key]

        return "Key not found!!!"
    
    def lookup(self, key):
        hashed = self.hash(key)

        if hashed in self.collection and key in self.collection[hashed]:
            return self.collection[hashed][key]
        return None
    
