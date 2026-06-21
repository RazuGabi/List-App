import flet as ft
import os

def main(page: ft.Page):
    page.title = "List App"

    current_row = None
    current_text = None

    addInput = ft.TextField(
        label="New Item's name:"
    )

    editInput = ft.TextField(
        label="Item's name:"
    )

    addDialog = ft.AlertDialog(
        title=ft.Text("Add new item"),
        content = addInput,
        actions=[
            ft.TextButton("OK", on_click=lambda e: addItem(e)),
            ft.TextButton("CANCEL", on_click=lambda e: closeAdd(e))
        ]
    )

    editDialog = ft.AlertDialog(
        title=ft.Text("Edit item"),
        content = editInput,
        actions=[
            ft.TextButton("OK", on_click=lambda e: saveEdit(e)),
            ft.TextButton("CANCEL", on_click=lambda e: closeEdit(e))
        ]
    )

    errorDialog = ft.AlertDialog(
        title=ft.Text("Error"),
        content = ft.Text(
            "ERROR",
            weight=ft.FontWeight.BOLD,
            size=40
        ),
        actions=[
            ft.TextButton("OK", on_click=lambda e: closeError(e))
        ]
    )

    clearDialog = ft.AlertDialog(
        title=ft.Text("Delete list"),
        content = ft.Text(
            "Are you sure you want to delete the list?",
            size = 25,
            weight=ft.FontWeight.BOLD,
        ),
        actions=[
            ft.TextButton("YES", on_click=lambda e: clearList(e)),
            ft.TextButton("NO", on_click=lambda e: closeClear(e))
        ]
    )

    def openAddDialog(e):
        page.show_dialog(addDialog)
        page.update()

    def openClearDialog(e):
        page.show_dialog(clearDialog)
        page.update()
    
    def openEditDialog(e, row):
        global current_row, current_text
        current_row = row
        current_text = row.controls[0].controls[1]
        editInput.value = current_text.value
        page.show_dialog(editDialog)
        page.update()

    def closeError(e):
        errorDialog.open = False
        if addDialog.open:
            addDialog.open = False
        page.update()
    
    def closeEdit(e):
        editDialog.open = False
        page.update()

    def closeAdd(e):
        addDialog.open = False
        page.update()

    def closeClear(e):
        clearDialog.open = False
        page.update()
    
    def saveEdit(e):
        global current_text

        current_text.value = editInput.value

        editDialog.open = False
        page.update()
    
    def addItem(e):
        try:
            row = ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
            )

            row.controls = [
                ft.Row([
                    ft.Checkbox(),
                    ft.Text(
                        str(addInput.value),
                        color="#009DFF",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                    )
                ]),

                ft.Row([
                    ft.IconButton(
                        icon = ft.Icons.EDIT,
                        on_click=lambda e, r=row: openEditDialog(e, r)
                    ),
                    ft.IconButton(
                        icon = ft.Icons.DELETE,
                        on_click=lambda e, r=row: deleteItem(r)
                    ),
                ])
            ]

            items.controls.append(row)
            addInput.value = ""
            addDialog.open = False
        except Exception as e:
            page.show_dialog(errorDialog)
        page.update()
    
    def clearList(e):
        items.controls.clear()
        clearDialog.open = False
        page.update()
    
    def deleteItem(row):
        items.controls.remove(row)
        page.update()

    def editItem(row):
        text = row.controls[0].controls[1]  # Checkbox + Text
        page.show_dialog(editDialog)
        text.value = editInput.value
        page.update()

    def saveList(e):
        try:
            with open("list.txt", "w", encoding="utf-8") as f:
                for item in items.controls:
                    f.write(item.value + "\n")
        except Exception as e:
            page.show_dialog(errorDialog)
        page.update()

    def loadList(e):
        try:
            items.controls.clear()

            with open("list.txt", "r", encoding="utf-8") as f:
                for line in f:
                    items.controls.append(
                        ft.Text(
                            str(line.strip()),
                            color="#009DFF",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                        )
                    )
        except Exception as e:
            page.show_dialog(errorDialog)
        page.update()
    
    page.appbar = ft.AppBar(
        title="List App",
        center_title=True,
        bgcolor="#009DFF",
        color="white",
        actions=[
            ft.IconButton(ft.Icons.ADD, on_click=openAddDialog),
            ft.IconButton(ft.Icons.DELETE, on_click=lambda e: openClearDialog(e)),
            ft.IconButton(ft.Icons.SAVE, on_click=saveList),
            ft.IconButton(ft.Icons.FILE_OPEN, on_click=loadList),
        ],
    )

    items = ft.ListView(
        expand = True,
        spacing = 10,
        padding=20
    )

    page.add(items)

ft.run(main)
