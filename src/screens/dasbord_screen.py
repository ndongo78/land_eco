
from flet import (
    Colors,
    Container,
    SafeArea,
    Text,
)


def dasbord_screen():
    
    return SafeArea(
        expand= True,
        content=Container(
            expand= True,
            bgcolor= Colors.WHITE,
            content= Text("hello world", color=Colors.WHITE,),
            ),
    )