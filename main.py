import flet as ft


def main(page: ft.Page):
    page.title = "Receta - Petit Panes"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 0

    # --- Datos base de la receta (para 12 petit panes) ---
    porciones_base = 12

    ingredientes_base = [
        {"nombre": "Harina de trigo 0000", "cantidad": 500, "unidad": "g"},
        {"nombre": "Agua tibia", "cantidad": 280, "unidad": "ml"},
        {"nombre": "Levadura fresca", "cantidad": 15, "unidad": "g"},
        {"nombre": "Azúcar", "cantidad": 20, "unidad": "g"},
        {"nombre": "Sal", "cantidad": 10, "unidad": "g"},
        {"nombre": "Manteca pomada", "cantidad": 40, "unidad": "g"},
        {"nombre": "Huevo", "cantidad": 1, "unidad": "unidad"},
        {"nombre": "Huevo para pincelar", "cantidad": 1, "unidad": "unidad"},
    ]

    pasos = [
        {
            "titulo": "Activar la levadura",
            "detalle": "Disolvé la levadura y el azúcar en el agua tibia. Dejá reposar 10 minutos hasta que espume.",
        },
        {
            "titulo": "Formar el bollo",
            "detalle": "En un bowl grande mezclá la harina con la sal. Agregá el agua con levadura, el huevo y la manteca. Integrá todo.",
        },
        {
            "titulo": "Amasar",
            "detalle": "Amasá sobre la mesada durante 10-12 minutos hasta lograr una masa lisa y elástica.",
        },
        {
            "titulo": "Primer leudado",
            "detalle": "Formá un bollo, colocalo en un bowl aceitado, tapá con film y dejá levar 1 hora o hasta duplicar el volumen.",
        },
        {
            "titulo": "Dividir y formar",
            "detalle": "Desgasificá la masa y dividila en porciones iguales. Formá bollitos prolijos y colocalos en una placa con papel manteca.",
        },
        {
            "titulo": "Segundo leudado",
            "detalle": "Tapá los petit panes y dejá levar 30-40 minutos más, hasta que dupliquen tamaño.",
        },
        {
            "titulo": "Pincelar",
            "detalle": "Pincelá cada pan con huevo batido para que tomen color dorado al hornear.",
        },
        {
            "titulo": "Hornear",
            "detalle": "Horneá a 190°C durante 18-20 minutos, hasta que estén dorados. Dejá enfriar sobre rejilla.",
        },
    ]

    # --- Estado: cantidad de porciones ---
    porciones_actuales = ft.Ref[ft.Text]()
    contenedor_ingredientes = ft.Ref[ft.Column]()

    def calcular_ingredientes(porciones):
        factor = porciones / porciones_base
        filas = []
        for ing in ingredientes_base:
            cantidad = ing["cantidad"] * factor
            if ing["unidad"] == "unidad":
                texto_cantidad = f"{round(cantidad)}"
            else:
                texto_cantidad = f"{cantidad:.0f}" if cantidad >= 10 else f"{cantidad:.1f}"
            filas.append(
                ft.Row(
                    [
                        ft.Icon(ft.Icons.CIRCLE, size=8, color=ft.Colors.BROWN_400),
                        ft.Text(ing["nombre"], size=15, expand=True),
                        ft.Text(
                            f"{texto_cantidad} {ing['unidad']}",
                            size=15,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.BROWN_700,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.START,
                )
            )
        return filas

    def actualizar_porciones(delta):
        actual = int(porciones_actuales.current.value)
        nuevo = max(4, actual + delta)
        porciones_actuales.current.value = str(nuevo)
        contenedor_ingredientes.current.controls = calcular_ingredientes(nuevo)
        page.update()

    # --- Selector de porciones ---
    selector_porciones = ft.Row(
        [
            ft.IconButton(
                icon=ft.Icons.REMOVE_CIRCLE_OUTLINE,
                icon_color=ft.Colors.BROWN_700,
                on_click=lambda e: actualizar_porciones(-2),
            ),
            ft.Column(
                [
                    ft.Text(str(porciones_base), ref=porciones_actuales, size=22, weight=ft.FontWeight.BOLD),
                    ft.Text("petit panes", size=12, color=ft.Colors.GREY_600),
                ],
                spacing=0,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            ft.IconButton(
                icon=ft.Icons.ADD_CIRCLE_OUTLINE,
                icon_color=ft.Colors.BROWN_700,
                on_click=lambda e: actualizar_porciones(2),
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    # --- Tarjeta de ingredientes ---
    tarjeta_ingredientes = ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(ft.Icons.SHOPPING_BASKET, color=ft.Colors.BROWN_700),
                        ft.Text("Ingredientes", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BROWN_900),
                    ]
                ),
                selector_porciones,
                ft.Divider(),
                ft.Column(calcular_ingredientes(porciones_base), ref=contenedor_ingredientes, spacing=10),
            ],
            spacing=15,
        ),
        bgcolor=ft.Colors.WHITE,
        border_radius=16,
        padding=20,
        width=520,
        shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK)),
    )

    # --- Tarjeta de pasos (con checkboxes para ir tildando el progreso) ---
    filas_pasos = []
    for i, paso in enumerate(pasos, start=1):
        filas_pasos.append(
            ft.Container(
                content=ft.Row(
                    [
                        ft.Checkbox(value=False, active_color=ft.Colors.BROWN_700),
                        ft.Column(
                            [
                                ft.Text(f"{i}. {paso['titulo']}", size=16, weight=ft.FontWeight.BOLD),
                                ft.Text(paso["detalle"], size=13, color=ft.Colors.GREY_700),
                            ],
                            spacing=2,
                            expand=True,
                        ),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.START,
                ),
                padding=ft.Padding.symmetric(vertical=8),
            )
        )

    tarjeta_pasos = ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(ft.Icons.MENU_BOOK, color=ft.Colors.BROWN_700),
                        ft.Text("Preparación", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BROWN_900),
                    ]
                ),
                ft.Divider(),
                ft.Column(filas_pasos, spacing=0),
            ],
            spacing=15,
        ),
        bgcolor=ft.Colors.WHITE,
        border_radius=16,
        padding=20,
        width=520,
        shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK)),
    )

    # --- Encabezado ---
    encabezado = ft.Container(
        content=ft.Column(
            [
                ft.Text("🥐 Petit Panes", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ft.Text("Receta casera paso a paso", size=14, color=ft.Colors.AMBER_100),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=4,
        ),
        bgcolor=ft.Colors.BROWN_700,
        padding=ft.Padding.symmetric(vertical=30, horizontal=20),
        alignment=ft.Alignment.CENTER,
        width=float("inf"),
    )

    contenido = ft.Column(
        [
            encabezado,
            ft.Container(height=20),
            tarjeta_ingredientes,
            ft.Container(height=20),
            tarjeta_pasos,
            ft.Container(height=30),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    # Fondo de imagen (assets/fondo.jpg)
    fondo = ft.Container(
        content=contenido,
        image=ft.DecorationImage(
            src="fondo.jpg",
            fit=ft.BoxFit.COVER,
        ),
        expand=True,
    )

    page.add(fondo)


ft.run(main, assets_dir="assets")
