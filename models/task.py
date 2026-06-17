from datetime import datetime
import json

class Task():

    id = 0

    def __init__(self, titre, desc="", done = False):
        
        self._titre = titre
        self._desc = desc
        self._done = done
        self._created_at = datetime.now().isoformat(timespec="seconds")
        Task.id +=1
        self.id = Task.id
        
#region getset

    @property
    def titre(self):
        return self._titre
    
    
    @titre.setter
    def titre(self, value):
        self._titre = value

    @property
    def desc(self):
        return self._desc
    
    
    @desc.setter
    def desc(self, value):
        self._desc = value
    
    @property
    def done(self):
        return self._done
    
    
    @done.setter
    def done(self, value):
        self._done = value
    
    @property
    def created_at(self):
        return self._created_at
    
    
    @created_at.setter
    def created_at(self, value):
        self._created_at = value

#endregion name


    def to_dict(self):
        return {
            "id": self.id,
            "titre": self.titre,
            "description": self.desc,
            "done": self.done,
            "created_at": self.created_at,
        }