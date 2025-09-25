import utils.transport
import utils.session
{
    "name": "Task Manager",
    "version": "1.0",
    "summary": "Gestor simple de tareas para pruebas",
    "category": "Productivity",
    "author": "Tu Nombre",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/task_menu.xml",
        "views/task_views.xml",
        "report/task_report.xml"
    ],
    "application": True
}
