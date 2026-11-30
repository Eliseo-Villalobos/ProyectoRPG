"""Novela visual de Frutilandia. Ejecutar con: python interfaz.py"""
import tkinter as tk
import tkinter.font as tkfont
from tkinter import messagebox
import math
import time
from pathlib import Path
from partidas import RUTA_PARTIDA, guardar_partida, cargar_partida
from finales import cargar_finales, guardar_final

from PIL import Image, ImageOps, ImageTk

from escenarios import FONDOS, NOMBRES, fondo_para, nombre_escenario
from historia import historia, INTRODUCCION
from juego import (es_final, formatear_texto, opciones_disponibles,
                   procesar_decision, validar_historia, contexto, SIN_COBROS,
                   TURNOS_PARA_COBRO, es_evento, lista_de_finales, nombre_final)
from personajes import PERSONAJES
from iconos import crear_icono, icono_objeto
from arte_personajes import (EXPRESIONES, clave_jugador,
                             cargar_sprite, expresion_para)

BG = "#251c29"
PANEL = "#3b2930"
INK = "#f5eee0"
MUTED = "#b9c8cc"
ACCENT = "#ffda86"
PAPEL = "#f5dfb5"
TINTA = "#442c31"
BORDE = "#bd7849"


class Frutinovela(tk.Tk):
    def __init__(self, archivo_partida=None, autoguardado=True):
        super().__init__()
        self.title("Frutinovela · El secreto helado")
        self.geometry("1280x800")
        self.minsize(960, 640)
        self.configure(bg=BG)
        self.nodo, self.jugador, self.resultado = 1, None, ""
        self.archivo_partida = Path(archivo_partida) if archivo_partida is not None else RUTA_PARTIDA
        self.autoguardado = autoguardado
        self.archivo_finales = self.archivo_partida.parent / "finales_desbloqueados.json"
        self._error_guardado_avisado = False
        self.protocol("WM_DELETE_WINDOW", self.al_cerrar)
        self.ultimo_fondo = "mercado"
        self.imagenes, self.sprites = {}, {}
        self.fotos_personajes, self.actores = [], []
        self._resize_job = self._texto_job = self._anim_job = None
        self.cambios, self.expresion_actual = {}, "normal"
        self._escena_inicio = time.monotonic()
        self.animaciones = tk.BooleanVar(value=True)
        self.menu_abierto = self.mochila_abierta = False
        self.acciones_abiertas = False
        self.opciones_actuales = []
        self.iconos = {k: crear_icono(self, k) for k in
                       ("vida", "monedas", "energia", "mochila", "llave", "libreta",
                        "manual", "telefono", "hielo", "congelador", "campana",
                        "bicicleta", "saborizador", "autografo", "menu", "pantalla",
                        "descanso", "soplete", "documento", "foto", "semillas", "sombrero",
                        "latas", "yate", "collar", "meteorito", "extension", "guante", "secadora")}
        self.canvas = tk.Canvas(self, bg=BG, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.programar_fondo)
        self.canvas.bind("<Button-1>", self.cerrar_paneles)

        # Indicadores compactos sobre la escena, sin panel lateral.
        self.hud = self.panel(self.canvas)
        self.estado = tk.Label(self.hud, bg=PANEL, fg=INK, anchor="w",
                               font=("Consolas", 12, "bold"), padx=10, pady=3)
        self.estado.pack(fill="x")
        self.fila_stats = tk.Frame(self.hud, bg=PANEL)
        self.fila_stats.pack(fill="x", padx=6, pady=(0, 5))
        self.aviso_estado = tk.Label(self.hud, bg=PANEL, fg="#ffad96", anchor="w",
                                     padx=10, pady=3, font=("Consolas", 9))
        self.stats = {}
        for clave in ("vida", "dinero", "energia"):
            icono = "monedas" if clave == "dinero" else clave
            label = tk.Label(self.fila_stats, image=self.iconos[icono], compound="left",
                             bg=PANEL, fg=INK, font=("Consolas", 12, "bold"), padx=5)
            label.pack(side="left", padx=3)
            self.ayuda(label, {"vida": "Vida", "dinero": "Monedas", "energia": "Energía"}[clave])
            self.stats[clave] = label

        self.controles = tk.Frame(self.canvas, bg=BG)
        self.bolsa = self.boton(self.controles, " 0", self.alternar_mochila,
                                imagen=self.iconos["mochila"])
        self.bolsa.pack(side="left", padx=(0, 5))
        self.ayuda(self.bolsa, "Mochila · I")
        self.boton_cuidados = self.boton(self.controles, " 0", self.alternar_acciones,
                                         imagen=self.iconos["descanso"])
        self.boton_cuidados.pack(side="left", padx=(0, 5))
        self.ayuda(self.boton_cuidados, "Descansar, curarte o trabajar · C")
        b = self.boton(self.controles, "", self.alternar_pantalla,
                       imagen=self.iconos["pantalla"])
        b.pack(side="left", padx=(0, 5))
        self.ayuda(b, "Pantalla completa · F11")
        b = self.boton(self.controles, "", self.alternar_menu, imagen=self.iconos["menu"])
        b.pack(side="left")
        self.ayuda(b, "Menú · Esc")

        self.menu = self.panel(self.canvas)
        tk.Label(self.menu, text="MENÚ", bg=PANEL, fg=ACCENT,
                 font=("Consolas", 12, "bold"), pady=8).pack(fill="x")
        self.boton(self.menu, "Nueva partida", self.reiniciar).pack(fill="x", padx=8, pady=4)
        self.boton_guardar = self.boton(self.menu, "Guardar partida", self.guardar_actual)
        self.boton_guardar.pack(fill="x", padx=8, pady=4)
        self.boton_cargar = self.boton(self.menu, "Continuar partida", self.cargar_actual)
        self.boton_cargar.pack(fill="x", padx=8, pady=4)
        self.boton(self.menu, "Introducción", self.mostrar_introduccion).pack(fill="x", padx=8, pady=4)
        self.boton_finales = self.boton(self.menu, "Finales desbloqueados", self.mostrar_finales)
        self.boton_finales.pack(fill="x", padx=8, pady=4)
        self.estado_guardado = tk.Label(self.menu, text="Guardado automático", bg=PANEL,
                                        fg=MUTED, font=("Consolas", 9), pady=4)
        self.estado_guardado.pack(fill="x")
        tk.Checkbutton(self.menu, text="Animaciones", variable=self.animaciones,
                       command=self.cambiar_animaciones, bg=PANEL, fg=INK,
                       selectcolor=BG, activebackground=PANEL, activeforeground=INK,
                       font=("Consolas", 11)).pack(fill="x", padx=8, pady=8)
        self.boton(self.menu, "Volver al juego", self.alternar_menu).pack(fill="x", padx=8, pady=(0, 8))
        self.inventario = self.panel(self.canvas)
        tk.Label(self.inventario, text="EN TU MOCHILA", bg=PANEL, fg=ACCENT,
                 font=("Consolas", 11, "bold"), pady=8).pack(fill="x")
        contenido = tk.Frame(self.inventario, bg=PANEL)
        contenido.pack(fill="both", expand=True, padx=5, pady=(0, 6))
        self.scroll_inventario = tk.Canvas(contenido, bg=PANEL, width=280,
                                           height=320, highlightthickness=0)
        barra = tk.Scrollbar(contenido, command=self.scroll_inventario.yview, width=10)
        barra.pack(side="right", fill="y")
        self.scroll_inventario.configure(yscrollcommand=barra.set)
        self.scroll_inventario.pack(side="left", fill="both", expand=True)
        self.items_inventario = tk.Frame(self.scroll_inventario, bg=PANEL)
        self.scroll_inventario.create_window(0, 0, window=self.items_inventario, anchor="nw")
        self.items_inventario.bind("<Configure>", lambda _e: self.scroll_inventario.configure(
            scrollregion=self.scroll_inventario.bbox("all")))
        self.scroll_inventario.bind("<MouseWheel>", self.rueda_inventario)
        self.barra_objetos = tk.Frame(self.canvas, bg=BG)
        self.panel_acciones = self.panel(self.canvas)
        tk.Label(self.panel_acciones, text="CUIDADOS Y TRABAJO", bg=PANEL, fg=ACCENT,
                 font=("Consolas", 11, "bold"), pady=8).pack(fill="x")
        self.acciones = tk.Frame(self.panel_acciones, bg=PANEL)
        self.acciones.pack(fill="x", padx=7, pady=(0, 7))

        # Caja de diálogo cálida y pequeña, integrada en el borde inferior.
        self.dialogo = tk.Frame(self.canvas, bg=PAPEL, highlightthickness=3,
                                highlightbackground=BORDE, bd=2, relief="ridge")
        cabecera = tk.Frame(self.dialogo, bg=PANEL)
        cabecera.pack(fill="x")
        self.capitulo = tk.Label(cabecera, bg=PANEL, fg=ACCENT, anchor="w",
                                 font=("Consolas", 11, "bold"), padx=12, pady=5)
        self.capitulo.pack(side="left", fill="x", expand=True)
        self.reaccion = tk.Label(cabecera, bg=PANEL, fg=INK,
                                 padx=12, font=("Consolas", 10))
        self.reaccion.pack(side="right")
        text_frame = tk.Frame(self.dialogo, bg=PAPEL)
        text_frame.pack(fill="x", padx=12, pady=(6, 2))
        self.fuente_relato = tkfont.Font(family="Consolas", size=12)
        self.relato = tk.Text(text_frame, bg=PAPEL, fg=TINTA, wrap="word", relief="flat",
                             font=self.fuente_relato, padx=2, pady=2, spacing3=3,
                             height=3, cursor="arrow", takefocus=False,
                             highlightthickness=0, selectbackground="#e5b56e")
        scroll = tk.Scrollbar(text_frame, command=self.relato.yview, width=9)
        scroll.pack(side="right", fill="y")
        self.relato.configure(yscrollcommand=scroll.set)
        self.relato.pack(fill="x", expand=True)
        self.relato.bind("<Button-1>", lambda _e: self.completar_texto())
        self.relato.tag_configure("resultado", foreground="#8a513b",
                                  font=("Consolas", 11, "italic"))
        self.decisiones = tk.Frame(self.dialogo, bg=PAPEL)
        self.decisiones.pack(fill="x", padx=8, pady=(0, 6))
        self.decisiones.columnconfigure(0, weight=1, uniform="opcion")
        self.decisiones.columnconfigure(1, weight=1, uniform="opcion")
        self.bind("<Key>", self.atajo)
        self.bind("<space>", self.completar_texto_evento)
        self.bind("<F11>", self.alternar_pantalla)
        self.bind("<Escape>", self.escapar)
        self.bind("<i>", lambda _e: self.alternar_mochila())
        self.bind("<I>", lambda _e: self.alternar_mochila())
        self.bind("<c>", lambda _e: self.alternar_acciones())
        self.bind("<C>", lambda _e: self.alternar_acciones())
        self.mostrar()
        try:
            self.state("zoomed")
        except tk.TclError:
            pass

    def panel(self, parent):
        return tk.Frame(parent, bg=PANEL, highlightthickness=2,
                        highlightbackground=BORDE, bd=1, relief="ridge")

    def boton(self, parent, texto, comando, imagen=None):
        b = tk.Button(parent, text=texto, image=imagen or "", compound="left",
                      command=comando, bg=PANEL, fg=INK,
                      activebackground="#715044", activeforeground="#fff3cf",
                      font=("Consolas", 10), relief="flat", bd=0,
                      padx=9, pady=7, cursor="hand2", anchor="w", justify="left",
                      highlightthickness=2, highlightbackground=BORDE,
                      highlightcolor=ACCENT, takefocus=True)
        if imagen is None:
            b.bind("<Configure>", lambda e: b.configure(wraplength=max(100, e.width - 26)))
        b.bind("<Enter>", lambda _e: b.configure(bg="#715044"))
        b.bind("<Leave>", lambda _e: b.configure(bg=PANEL))
        b.bind("<space>", self.completar_texto_evento)
        return b

    def ayuda(self, widget, texto):
        widget.bind("<Enter>", lambda e: self.mostrar_ayuda(texto, e), add="+")
        widget.bind("<Leave>", lambda _e: self.ocultar_ayuda(), add="+")

    def mostrar_ayuda(self, texto, event):
        self.ocultar_ayuda()
        x = min(max(140, event.x_root - self.canvas.winfo_rootx()), self.canvas.winfo_width()-140)
        y = event.y_root - self.canvas.winfo_rooty() + 28
        item = self.canvas.create_text(x, y, text=texto, fill=INK, anchor="n",
                                       width=240, justify="center", font=("Consolas", 10), tags="ayuda")
        box = self.canvas.bbox(item)
        fondo = self.canvas.create_rectangle(box[0]-8, box[1]-5, box[2]+8, box[3]+5,
                                             fill=PANEL, outline=BORDE, width=2, tags="ayuda")
        self.canvas.tag_lower(fondo, item)

    def ocultar_ayuda(self):
        self.canvas.delete("ayuda")

    def cerrar_paneles(self, _event=None):
        self.ocultar_ayuda()
        self.menu_abierto = self.mochila_abierta = False
        self.acciones_abiertas = False
        self.distribuir()

    def rueda_inventario(self, event):
        self.scroll_inventario.yview_scroll(-int(event.delta / 120), "units")
        return "break"

    def alternar_pantalla(self, _event=None):
        self.attributes("-fullscreen", not bool(self.attributes("-fullscreen")))
        return "break"

    def escapar(self, _event=None):
        if self.mochila_abierta:
            self.mochila_abierta = False
        elif self.acciones_abiertas:
            self.acciones_abiertas = False
        elif self.menu_abierto:
            self.menu_abierto = False
        elif self.attributes("-fullscreen"):
            self.attributes("-fullscreen", False)
        else:
            self.menu_abierto = True
        self.distribuir()
        return "break"

    def alternar_menu(self):
        self.menu_abierto = not self.menu_abierto
        self.mochila_abierta = False
        self.acciones_abiertas = False
        self.distribuir()

    def alternar_mochila(self):
        self.mochila_abierta = not self.mochila_abierta
        self.menu_abierto = False
        self.acciones_abiertas = False
        self.distribuir()

    def alternar_acciones(self):
        if not any("accion" in op for op in self.opciones_actuales):
            return
        self.acciones_abiertas = not self.acciones_abiertas
        self.menu_abierto = self.mochila_abierta = False
        self.distribuir()

    def actualizar_hud(self):
        obtenidos = cargar_finales(self.archivo_finales)
        self.boton_finales.configure(text=f"Finales {len(obtenidos)}/{len(lista_de_finales(historia))}")
        self.boton_guardar.configure(state="normal" if self.jugador else "disabled")
        self.boton_cargar.configure(state="normal" if self.archivo_partida.is_file() else "disabled")
        self.estado.configure(text=(f"{self.jugador['nombre']} · {self.jugador['decisiones']} decisiones"
                                    if self.jugador else "FRUTINOVELA"))
        if self.jugador:
            self.fila_stats.pack(fill="x", padx=6, pady=(0, 5))
        else:
            self.fila_stats.pack_forget()
        for clave, label in self.stats.items():
            valor = (f"{self.jugador['vida']}/{self.jugador['vida_max']}" if clave == "vida"
                     and self.jugador else self.jugador[clave] if self.jugador else "—")
            label.configure(text=f" {valor}")
        avisos = []
        if self.jugador:
            j = self.jugador
            if j["agotado"]:
                avisos.append("AGOTADO")
            if j["dinero"] < 0:
                avisos.append(f"Deuda {abs(j['dinero'])}")
                lugar = j.get("regreso", self.nodo) if es_evento(self.nodo) else self.nodo
                if contexto(lugar) in SIN_COBROS or "mango_esclavo" in j["flags"]:
                    avisos.append("cobros en pausa")
                elif not es_final(historia, self.nodo):
                    avisos.append(f"cobro {j['nivel_deuda']}/3" if es_evento(self.nodo)
                                  else f"cobro en {max(0, TURNOS_PARA_COBRO-j['turnos_en_deuda'])} turnos")
        self.aviso_estado.configure(text=" · ".join(avisos))
        if avisos:
            self.aviso_estado.pack(fill="x")
        else:
            self.aviso_estado.pack_forget()
        for panel in (self.items_inventario, self.barra_objetos):
            for child in panel.winfo_children():
                child.destroy()
        items = self.jugador["inventario"] if self.jugador else []
        self.bolsa.configure(text=f" {len(items)}")
        if not items:
            tk.Label(self.items_inventario, text="Todavía no hay objetos.", bg=PANEL,
                     fg=INK, font=("Consolas", 10), padx=12, pady=10).pack()
        for i, item in enumerate(items):
            foto = self.iconos[icono_objeto(item)]
            label = tk.Label(self.items_inventario, text="  " + item, image=foto, compound="left",
                             bg=PANEL, fg=INK, anchor="w", font=("Consolas", 10),
                             padx=10, pady=3, wraplength=260, justify="left")
            label.pack(fill="x")
            label.bind("<MouseWheel>", self.rueda_inventario)
            if i < 4:
                slot = self.boton(self.barra_objetos, "", self.alternar_mochila, imagen=foto)
                slot.pack(side="left", padx=2)
                self.ayuda(slot, item)
        self.scroll_inventario.yview_moveto(0)

    def distribuir(self):
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
        if min(w, h) < 2:
            return
        ancho = min(1120, w-44)
        self.hud.place(x=20, y=18)
        self.controles.place(x=w-20, y=18, anchor="ne")
        self.barra_objetos.place(x=w-20, y=80, anchor="ne")
        self.dialogo.place(x=w//2, y=h-18, anchor="s", width=ancho)
        # Calcular las líneas antes de animar el texto evita que el cuadro salte.
        espacio = max(250, ancho-55)
        lineas = 0
        for parrafo in getattr(self, "_texto_completo", "").split("\n"):
            linea = ""
            lineas += 1
            for palabra in parrafo.split():
                candidata = (linea + " " + palabra).strip()
                if linea and self.fuente_relato.measure(candidata) > espacio:
                    lineas += 1
                    linea = palabra
                else:
                    linea = candidata
        self.relato.configure(height=max(1, min(4, lineas)))
        for b in self.decisiones.winfo_children():
            span = int(b.grid_info().get("columnspan", 1))
            b.configure(wraplength=max(100, (ancho-36)*span//2-30))
        self.update_idletasks()
        self.scroll_inventario.configure(height=max(64, min(
            350, h-225, self.items_inventario.winfo_reqheight())))
        self.dialogo_alto = self.dialogo.winfo_reqheight()
        if self.menu_abierto:
            self.menu.place(x=w-20, y=78, anchor="ne", width=245)
            self.menu.lift()
        else:
            self.menu.place_forget()
        if self.mochila_abierta:
            self.inventario.place(x=w-20, y=135, anchor="ne", width=320)
            self.inventario.lift()
        else:
            self.inventario.place_forget()
        if self.acciones_abiertas:
            self.panel_acciones.place(x=w-20, y=135, anchor="ne", width=min(440, w-44))
            self.panel_acciones.lift()
        else:
            self.panel_acciones.place_forget()

    def atajo(self, event):
        if not self.menu_abierto and not self.mochila_abierta and event.char in "123456789" and event.char:
            indice = int(event.char) - 1
            if indice < len(self.opciones_actuales) and (
                    "accion" not in self.opciones_actuales[indice] or self.acciones_abiertas):
                self.elegir(indice)

    def reiniciar(self):
        if self.jugador and not messagebox.askyesno("Nueva partida", "¿Volver al inicio? Se perderá la partida actual."):
            return
        self.nodo, self.jugador, self.resultado = 1, None, ""
        self.cambios = {}
        self.menu_abierto = self.mochila_abierta = False
        self.acciones_abiertas = False
        self.mostrar()

    def elegir(self, indice):
        self.menu_abierto = self.mochila_abierta = False
        self.acciones_abiertas = False
        anteriores = {k: self.jugador[k] for k in ("vida", "dinero", "energia")} if self.jugador else None
        self.nodo, self.resultado, self.jugador = procesar_decision(
            historia, self.nodo, indice, self.jugador)
        self.cambios = {k: self.jugador[k] - valor for k, valor in anteriores.items()} if anteriores else {}
        if self.nodo == 1:   # El collar de hielo reinicia todo: se vuelve a elegir personaje.
            self.jugador, self.cambios = None, {}
        self.mostrar()
        if self.autoguardado:
            self.guardar_actual(silencioso=True)
            self.registrar_final_actual()

    def mostrar_info(self, titulo, texto):
        ventana = tk.Toplevel(self)
        ventana.transient(self)
        ventana.title(titulo)
        ventana.geometry("720x500")
        ventana.configure(bg=PANEL)
        tk.Label(ventana, text=titulo, bg=PANEL, fg=ACCENT,
                 font=("Consolas", 14, "bold"), pady=12).pack(fill="x")
        cuerpo = tk.Text(ventana, bg=PAPEL, fg=TINTA, wrap="word", font=("Consolas", 12),
                         padx=15, pady=12, relief="flat")
        barra = tk.Scrollbar(ventana, command=cuerpo.yview)
        barra.pack(side="right", fill="y")
        cuerpo.configure(yscrollcommand=barra.set)
        cuerpo.pack(fill="both", expand=True)
        cuerpo.insert("1.0", texto)
        cuerpo.configure(state="disabled")
        self.boton(ventana, "Cerrar", ventana.destroy).pack(fill="x", padx=10, pady=8)
        ventana.bind("<Return>", lambda _e: ventana.destroy())
        ventana.bind("<Escape>", lambda _e: ventana.destroy())
        ventana.focus_set()

    def mostrar_introduccion(self):
        self.mostrar_info("Frutinovela · Introducción", "\n\n".join(
            f"{i+1}/{len(INTRODUCCION)}\n{pagina}" for i, pagina in enumerate(INTRODUCCION)))

    def mostrar_finales(self):
        obtenidos = cargar_finales(self.archivo_finales)
        lineas = [f"{len(obtenidos)} de {len(lista_de_finales(historia))} finales desbloqueados.\n"]
        for final in lista_de_finales(historia):
            lineas.append("[✓] " + nombre_final(historia, final) if final in obtenidos else "[ ] ???")
        self.mostrar_info("Finales desbloqueados", "\n".join(lineas))

    def registrar_final_actual(self):
        if not es_final(historia, self.nodo):
            return
        try:
            finales = guardar_final(self.nodo, self.archivo_finales)
            self.boton_finales.configure(text=f"Finales {len(finales)}/{len(lista_de_finales(historia))}")
            self.capitulo.configure(text=f"{nombre_final(historia, self.nodo)} · {len(finales)}/{len(lista_de_finales(historia))} finales")
        except OSError:
            messagebox.showwarning("Finales", "La partida terminó, pero no se pudo guardar el final desbloqueado.")

    def guardar_actual(self, silencioso=False):
        if self.jugador is None:
            return False
        try:
            guardar_partida(self.nodo, self.jugador, self.resultado, self.ultimo_fondo,
                            self.animaciones.get(), self.archivo_partida)
        except (OSError, ValueError) as error:
            self.estado_guardado.configure(text="No se pudo guardar", fg="#ffad96")
            if not silencioso or not self._error_guardado_avisado:
                messagebox.showerror("Guardar partida", f"No se pudo guardar la partida.\n{error}")
                self._error_guardado_avisado = True
            return False
        self._error_guardado_avisado = False
        self.estado_guardado.configure(text="Partida guardada", fg=ACCENT)
        self.boton_cargar.configure(state="normal")
        return True

    def cargar_actual(self):
        try:
            datos = cargar_partida(self.archivo_partida)
        except (OSError, ValueError, TypeError, RecursionError) as error:
            messagebox.showerror("Continuar partida", f"No se pudo cargar la partida.\n{error}")
            return False
        # Aplicar únicamente después de validar todo; un archivo malo no borra el juego.
        self.nodo, self.jugador = datos["nodo"], datos["jugador"]
        self.resultado, self.ultimo_fondo = datos["resultado"], datos["ultimo_fondo"]
        self.animaciones.set(datos["animaciones"])
        self.cambios = {}
        self.menu_abierto = self.mochila_abierta = self.acciones_abiertas = False
        self.mostrar()
        self.estado_guardado.configure(text="Partida recuperada", fg=ACCENT)
        if self.autoguardado:
            self.registrar_final_actual()
        return True

    def al_cerrar(self):
        if self.autoguardado and self.jugador and not self.guardar_actual(silencioso=True):
            if not messagebox.askyesno("Salir", "La partida no se guardó. ¿Salir de todos modos?"):
                return
        self.destroy()

    def mostrar(self):
        self._escena_inicio = time.monotonic()
        self.expresion_actual = expresion_para(self.nodo, self.jugador, self.cambios)
        for child in self.decisiones.winfo_children():
            child.destroy()
        for child in self.acciones.winfo_children():
            child.destroy()
        final = es_final(historia, self.nodo)
        if self.nodo != "game_over":
            self.ultimo_fondo = fondo_para(self.nodo, self.jugador)
        self.capitulo.configure(text="ELIGE A TU PROTAGONISTA" if self.nodo == 1 else
                                ("DESENLACE · " if final else "") +
                                (NOMBRES[self.ultimo_fondo] if self.nodo == "game_over"
                                 else nombre_escenario(self.nodo, self.jugador)))
        resultado = formatear_texto(self.resultado, self.jugador) + "\n" if self.resultado else ""
        self.iniciar_texto(resultado, formatear_texto(historia[self.nodo]["texto"], self.jugador))
        opciones = opciones_disponibles(historia, self.nodo, self.jugador)
        self.opciones_actuales = opciones
        narrativas = [(i, op) for i, op in enumerate(opciones) if "accion" not in op]
        fijas = [(i, op) for i, op in enumerate(opciones) if "accion" in op]
        self.boton_cuidados.configure(text=f" {len(fijas)}", state="normal" if fijas else "disabled")
        if not fijas:
            self.acciones_abiertas = False
        for i, op in enumerate(opciones):
            texto = f"{i + 1}  {formatear_texto(op['texto'], self.jugador)}"
            if "personaje" in op:
                p = PERSONAJES[op["personaje"]]
                # El texto largo se conserva en consola; aquí las ilustraciones y
                # los recursos iniciales evitan repetir datos en botones enormes.
                texto = f"{i+1}  {p['nombre']} · Vida {p['vida']} / Monedas {p['dinero']} / Energía {p['energia']}"
            if "accion" in op:
                boton = self.boton(self.acciones, texto, lambda idx=i: self.elegir(idx))
                boton.pack(fill="x", pady=3)
            else:
                span = 2 if i == len(narrativas)-1 and len(narrativas) % 2 else 1
                boton = self.boton(self.decisiones, texto, lambda idx=i: self.elegir(idx))
                boton.grid(row=i//2, column=i%2, columnspan=span, sticky="nsew", padx=3, pady=3)
            boton.indice_opcion = i
        if final:
            self.boton(self.decisiones, "Volver a jugar", self.reiniciar).grid(
                row=0, column=0, columnspan=2, sticky="ew", padx=3, pady=3)
        self.actualizar_hud()
        etiquetas = {"vida": "Vida", "dinero": "Monedas", "energia": "Energía"}
        deltas = [f"{etiquetas[k]} {v:+d}" for k, v in self.cambios.items() if v]
        emocion = EXPRESIONES[self.expresion_actual] if self.jugador else "1–4 para elegir"
        self.reaccion.configure(text=" · ".join([emocion] + deltas),
                                fg="#ffad96" if any(v < 0 for v in self.cambios.values()) else ACCENT)
        self.dibujar_fondo()

    def programar_fondo(self, _event=None):
        if self._resize_job:
            self.after_cancel(self._resize_job)
        self._resize_job = self.after(90, self.dibujar_fondo)

    def dibujar_fondo(self):
        if self._resize_job:
            self.after_cancel(self._resize_job)
        self._resize_job = None
        clave = self.ultimo_fondo
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
        if min(w, h) < 2:
            return
        self.distribuir()
        self.detener_movimiento()
        self.actores = []
        self.canvas.delete("all")
        try:
            if clave not in self.imagenes:
                with Image.open(FONDOS / f"{clave}.png") as im:
                    self.imagenes[clave] = im.convert("RGB")
            # Cubrir la ventana integra el relato en el propio escenario.
            img = ImageOps.fit(self.imagenes[clave], (w, h), Image.Resampling.NEAREST)
            self.foto = ImageTk.PhotoImage(img)
            self.canvas.create_image(w // 2, h // 2, image=self.foto)
            self.dibujar_personajes(0, 0, w, h)
            if self.animaciones.get():
                self.animar_personajes()
        except (OSError, ValueError):
            self.canvas.create_text(w // 2, h // 2, text="No se pudo cargar el fondo\n" + clave,
                                    fill=MUTED, font=("Segoe UI", 14))

    def dibujar_personajes(self, x, y, ancho, alto):
        """Mantener las transparencias y las proporciones de cada ilustración."""
        self.fotos_personajes = []
        elegido = clave_jugador(self.jugador)
        claves = [elegido] if elegido else list(PERSONAJES)
        for indice, clave in enumerate(claves):
            try:
                expresion = self.expresion_actual if elegido else "normal"
                cache = (clave, expresion)
                if cache not in self.sprites:
                    self.sprites[cache] = cargar_sprite(clave, expresion)
                seleccion = elegido is None
                base = alto - self.dialogo_alto - 42
                limite = (max(1, int(ancho * 0.21)),
                          max(1, int(min(alto * 0.50, base - 100))))
                sprite = ImageOps.contain(self.sprites[cache], limite, Image.Resampling.NEAREST)
                foto = ImageTk.PhotoImage(sprite)
                self.fotos_personajes.append(foto)
                centro = x + ancho * ((indice + 0.5) / 4 if seleccion else 0.17)
                tag = f"actor_{indice}"
                self.canvas.create_image(centro, base, image=foto, anchor="s", tags=("personaje", tag))
                nombre = PERSONAJES[clave]["nombre"]
                etiqueta = self.canvas.create_text(centro, base + 13, text=nombre,
                                                  fill=INK, font=("Segoe UI", 10, "bold"),
                                                  tags=("nombre_personaje", tag))
                caja = self.canvas.bbox(etiqueta)
                placa = self.canvas.create_rectangle(caja[0]-8, caja[1]-3, caja[2]+8,
                                                     caja[3]+3, fill=BG, outline="", tags=tag)
                self.canvas.tag_lower(placa, etiqueta)
                self.actores.append({"tag": tag, "x": 0, "y": 0, "fase": indice * 0.8})
            except (OSError, ValueError):
                # La narración sigue funcionando aunque falte un recurso visual.
                continue

    def iniciar_texto(self, resultado, narracion):
        self.cancelar_tarea("_texto_job")
        self._texto_completo = resultado + narracion
        self._resultado_fin = len(resultado)
        self._texto_pos = 0
        self.relato.configure(state="normal")
        self.relato.delete("1.0", "end")
        self.relato.configure(state="disabled")
        self.relato.yview_moveto(0)
        if self.animaciones.get():
            self.revelar_texto()
        else:
            self.completar_texto()

    def escribir_hasta(self, fin):
        self.relato.configure(state="normal")
        self.relato.insert("end", self._texto_completo[self._texto_pos:fin])
        self._texto_pos = fin
        self.relato.tag_add("resultado", "1.0", f"1.0+{min(fin, self._resultado_fin)}c")
        self.relato.configure(state="disabled")

    def revelar_texto(self):
        self._texto_job = None
        self.escribir_hasta(min(len(self._texto_completo), self._texto_pos + 4))
        if self._texto_pos < len(self._texto_completo):
            self._texto_job = self.after(22, self.revelar_texto)

    def completar_texto(self):
        self.cancelar_tarea("_texto_job")
        if hasattr(self, "_texto_completo"):
            self.escribir_hasta(len(self._texto_completo))

    def completar_texto_evento(self, _event=None):
        self.completar_texto()
        return "break"

    def cancelar_tarea(self, atributo):
        tarea = getattr(self, atributo, None)
        if tarea:
            self.after_cancel(tarea)
            setattr(self, atributo, None)

    def detener_movimiento(self):
        self.cancelar_tarea("_anim_job")
        for actor in self.actores:
            self.canvas.move(actor["tag"], -actor["x"], -actor["y"])
            actor["x"], actor["y"] = 0, 0
        self.estado.configure(fg=INK)

    def animar_personajes(self):
        self._anim_job = None
        if not self.animaciones.get() or not self.actores:
            return
        t = time.monotonic() - self._escena_inicio
        entrada = round(18 * max(0, 1 - t / 0.28))
        golpe = self.cambios.get("vida", 0) < 0 and t < 0.6
        for actor in self.actores:
            # Movimiento de pocos píxeles enteros para mantener el pixel art nítido.
            x = entrada + (round(3 * math.sin(t * 45)) if golpe else 0)
            y = round(2 * math.sin(t * 2.6 + actor["fase"]))
            if self.expresion_actual == "feliz" and t < 0.6 and self.jugador:
                y -= round(6 * abs(math.sin(t * 9)))
            self.canvas.move(actor["tag"], x - actor["x"], y - actor["y"])
            actor["x"], actor["y"] = x, y
        self.estado.configure(fg="#ffad96" if golpe else INK)
        self._anim_job = self.after(40, self.animar_personajes)

    def cambiar_animaciones(self):
        self.completar_texto()
        self.detener_movimiento()
        if self.animaciones.get():
            self._escena_inicio = time.monotonic() - 1
            self.animar_personajes()

    def destroy(self):
        for atributo in ("_texto_job", "_anim_job", "_resize_job"):
            self.cancelar_tarea(atributo)
        super().destroy()


if __name__ == "__main__":
    errores = validar_historia(historia)
    if errores:
        raise ValueError("\n".join(errores))
    app = Frutinovela()
    app.after(400, app.mostrar_introduccion)   # Al abrir, presenta la historia y la situación inicial.
    app.mainloop()
