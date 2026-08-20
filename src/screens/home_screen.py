from flet import (
  Border,
  Card,
  Container,
  Column,
  Divider,
  GestureDetector,
  Margin,
  Text,
  Colors,
  Row,
  SafeArea,
  FontWeight,
  Icon,
  Icons,
  MainAxisAlignment,
  CrossAxisAlignment,
  )
from flet import Page
from components.btn_menu import btn_menu
from components.stat_card import stat_card
from client_data import clients as demo_clients
from database.services.client_service import ClientService
def home_screen(page, db=None):
  clients = ClientService(db).list_client() if db else demo_clients
  stats = Row(
    spacing=20,
    wrap=True,
    margin=Margin(top=20),
    controls=[
        stat_card(
            title="Clients",
            value="24",
            subtitle="+3 ce mois",
            icon=Icons.PEOPLE,
            bgcolor="#F1FAF2",
            icon_bgcolor="#8BE99B",
            subtitle_color=Colors.GREEN,
        ),

        stat_card(
            title="Devis en cours",
            value="8",
            subtitle="+2 ce mois",
            icon=Icons.ASSIGNMENT_OUTLINED,
            bgcolor="#F1F7FF",
            icon_bgcolor="#8FC3FF",
            subtitle_color=Colors.BLUE,
        ),

        stat_card(
            title="Projets en cours",
            value="5",
            subtitle="+1 ce mois",
            icon=Icons.WORK_OUTLINE,
            bgcolor="#FFF9E9",
            icon_bgcolor="#FFD85C",
            subtitle_color="#C38A00",
        ),

        stat_card(
            title="Chiffre d'affaires",
            value="12 450 €",
            subtitle="+15% ce mois",
            icon=Icons.EURO,
            bgcolor="#FBF2FF",
            icon_bgcolor="#C272F3",
            subtitle_color=Colors.PURPLE,
        ),
    ],
)
  

  
  btns_menu = Column(
    spacing=12,
    controls=[
      Text(
        "Actions rapides",
        size=24,
        color=Colors.BLACK,
        weight=FontWeight.BOLD,
      ),
      Row(
        controls=[
          btn_menu(
            on_tap=lambda e: page.go("/clients"),
            title="Ajouter un client",
            icon=Icons.PEOPLE,
            icon_color=Colors.BLUE,
          ),
          btn_menu(
            on_tap=lambda e: page.go("/devis"),
            title="Créer un devis",
            icon=Icons.DESCRIPTION_OUTLINED,
            icon_color=Colors.GREEN,
          ),
          btn_menu(
            on_tap=lambda e: page.go("/projets"),
            title="Nouvelle intervention",
            icon=Icons.WORK_OUTLINE,
            icon_color=Colors.ORANGE,
          ),
          btn_menu(
            on_tap=lambda e: page.go("/projets"),
            title="Nouvelle facture",
            icon=Icons.WORK_OUTLINE,
            icon_color=Colors.ORANGE,
          ),
        ]
      )
    ],
  )
  
  client_list = []
  for client in clients:
    client_list.append(
      Column(
        controls=[
          Row(
            alignment=MainAxisAlignment.SPACE_BETWEEN,
            controls=[
              Text(client.name, size=18,margin=10),
              Text(client.phone, size=18),
              Text(client.adress, size=18),
              Text(client.created_at.strftime("%d/%m/%Y"), margin=Margin(right=10),size=18),
              
            ]
          ),
          Divider(height=1, color=Colors.BLACK_12),
        ]
      )
    )
    
    
     
  return Container(
    expand=True,
    bgcolor= Colors.WHITE,
    padding= 20,
    content=Column(
    controls=[
       Row(
         alignment=MainAxisAlignment.SPACE_BETWEEN,
         vertical_alignment= CrossAxisAlignment.CENTER,
         controls=[
           Container(
             content=Column(
               controls=[
                 Text("Bonjour John", size= 24, color= Colors.BLACK, weight= FontWeight.BOLD),
                  Text("Voici un apperçu de votre activité aujourd'hui", color=Colors.BLACK)
                 ],
               ),
             ),
            Column(
              controls=[
                Row(
                  controls=[
                    Icon(icon=Icons.LIGHT_MODE, color= Colors.YELLOW_500, size=20,
                    ),
                    Text("24°"),
                    ],
                  ),
                  Text("Paris"),
                ],
              ),
           ],
         ),
         stats,
        #  actions rapide
        btns_menu,
        Column(
          margin= Margin(top=25),
          controls=[
            Text("Derniers clients", size=24, weight=FontWeight.BOLD),
            Container(
              border=Border.all(.5),
              border_radius=10,
              content=Column(
                controls=[
                  *client_list,
                ]
              ),
            )
          ]
        )
      ]
    )
    )
  
