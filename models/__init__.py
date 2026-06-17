from .task import Task

TASKS = [
    Task("Apprendre Flask", "Suivre le tutoriel officiel Flask et faire les exercices."),
    Task("Créer une API REST", "Implémenter les routes CRUD pour la gestion des tâches."),
    Task("Tester avec Postman", "Vérifier chaque endpoint avec Postman.", done=True),
]