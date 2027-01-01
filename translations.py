import locale
import os

def get_language():
    # Prioridad: LC_ALL > LC_MESSAGES > LANG (como hace gettext)
    for var in ("LC_ALL", "LC_MESSAGES", "LANG"):
        val = os.environ.get(var)
        if val:
            code = val.split(".")[0].split("_")[0].lower()
            if code == "es":
                return "es"
            return "en"
    # Fallback: locale del sistema
    try:
        lang = locale.getlocale()[0]
        if lang and lang.startswith("es"):
            return "es"
    except Exception:
        pass
    return "en"

LANG = get_language()

TRANSLATIONS = {
    "en": {
        # === Navegación principal ===
        "Agregar música": "Add music",
        "Artistas": "Artists",
        "Álbumes": "Albums",
        "Canciones": "Songs",
        "iPod": "iPod",
        "Toda la música": "All music",
        "Toda la biblioteca": "Entire library",
        "Listas": "Playlists",
        "Lista": "List",
        "Discos": "Discs",
        "Cuadrícula": "Grid",
        "Detalle": "Detail",
        "Nueva lista": "New playlist",
        "Importar": "Import",
        "Inteligente": "Smart",
        "No conectado": "Not connected",
        "Conectado": "Connected",
        "Conecta el iPod por USB y se detectará automáticamente": "Connect the iPod via USB and it will be detected automatically",
        "Sincronización global": "Global sync",
        "Sincronización selectiva…": "Selective sync...",
        "Sincronizar automáticamente al conectar": "Auto-sync on connect",
        "Ver contenido…": "View content...",
        "Expulsar": "Eject",
        "Restaurar Firmware…": "Restore Firmware...",
        "Música": "Music",
        "Cola": "Queue",
        "Podcasts": "Podcasts",
        "Mostrar letra": "Show lyrics",
        "Ocultar letra": "Hide lyrics",
        "Añadir a lista…": "Add to playlist...",
        "Añadir a lista": "Add to playlist",
        "Reproducir siguiente": "Play next",
        "Añadir a la cola": "Add to queue",
        "Eliminar": "Remove",
        "Información de la canción…": "Song information...",
        "Información del álbum…": "Album information...",
        "Enviar al iPod…": "Send to iPod...",
        "Enviar al iPod": "Send to iPod",
        "La cola está vacía": "Queue is empty",
        "Vaciar cola": "Clear queue",
        "Nueva lista de reproducción": "New playlist",
        "Nombre de la lista:": "Playlist name:",
        "Editar reglas": "Edit rules",
        "Exportar a .pls…": "Export to .pls...",
        "Sincronizar al iPod…": "Sync to iPod...",
        "Vaciar biblioteca": "Clear library",
        "Eliminar lista": "Delete playlist",
        "Quitar de la cola": "Remove from queue",
        "Ver información…": "View information...",
        "Copiar al PC…": "Copy to PC...",
        "Eliminar del iPod": "Remove from iPod",
        "Descargar selección": "Download selection",
        "Volver a Artistas": "Back to Artists",
        "Volver a Álbumes": "Back to Albums",
        "Volver a {}": "Back to {}",
        "Buscar…": "Search...",
        "Buscar": "Search",
        "Buscar podcasts en iTunes…": "Search podcasts on iTunes...",
        "Buscar información en línea…": "Search info online...",
        "Buscar carátula…": "Search cover art...",
        "Buscar carátula": "Search cover art",

        # === Etiquetas de los diálogos de información ===
        "Título:": "Title:",
        "Artista:": "Artist:",
        "Álbum:": "Album:",
        "Artista del Álbum:": "Album Artist:",
        "Género:": "Genre:",
        "Número de Pista:": "Track Number:",
        "Número de Disco:": "Disc Number:",
        "Año:": "Year:",
        "Editar metadatos": "Edit metadata",
        "Editar metadatos del álbum": "Edit album metadata",
        "Guardar en todas": "Save to all",
        "Guardar": "Save",
        "Cerrar": "Close",
        "Cancelar": "Cancel",

        # === Letras ===
        "Reproduce una canción para ver su letra aquí.": "Play a song to see its lyrics here.",
        "Buscando letra para {} — {}…": "Searching lyrics for {} — {}...",
        "Esta pista no tiene artista o título; no se puede buscar la letra.": "This track has no artist or title; cannot search for lyrics.",
        "Este es un episodio de podcast, no tiene letra.": "This is a podcast episode, it has no lyrics.",
        "Sin artista o título para buscar la letra.": "No artist or title to search for lyrics.",
        "No se encontró letra.": "No lyrics found.",
        "Error HTTP {} al buscar la letra.": "HTTP error {} searching for lyrics.",
        "Sin conexión: {}": "No connection: {}",

        # === Columnas ===
        "Título": "Title",
        "Artista": "Artist",
        "Álbum": "Album",
        "Dur.": "Dur.",
        "Repr.": "Plays",
        "Artista / Álbum / Canción": "Artist / Album / Song",
        "Playlist": "Playlist",
        "Pistas": "Tracks",
        "Autor": "Author",
        "Episodio": "Episode",
        "Fecha": "Date",
        "Estado": "Status",
        "Mis podcasts": "My podcasts",
        "Sincronizando {} canciones al iPod…": "Syncing {} songs to iPod...",
        "Sincronizando {} canciones y {} podcasts…": "Syncing {} songs and {} podcasts...",
        "Sincronizando al iPod: {}": "Syncing to iPod: {}",
        "Sincronizando podcast: {}": "Syncing podcast: {}",
        "Sincronización selectiva completada: {} canciones": "Selective sync complete: {} songs",
        ", {} lista(s) creada(s)": ", {} playlist(s) created",
        "Enviando {} canciones al iPod ({} ya estaban)…": "Sending {} songs to iPod ({} already there)...",
        "Enviadas {} canciones al iPod ({} ya estaban)": "Sent {} songs to iPod ({} already there)",
        "Comprobando {} canciones frente al iPod…": "Checking {} songs against iPod...",
        
        # === Diálogos y botones ===
        "Añadir": "Add",
        "Crear": "Create",
        "Continuar": "Continue",
        "Sincronizar": "Sync",
        "Exportar": "Export",
        "Entendido": "Got it",
        "Sincronizar Ahora": "Sync Now",
        "Sincronizar selección": "Sync selection",
        "Copiar aquí": "Copy here",
        "Usar esta información": "Use this information",
        "Usar archivo local…": "Use local file...",
        "Usar esta carátula": "Use this cover art",
        "Usar esta imagen": "Use this image",
        "Sugerencias encontradas": "Suggestions found",
        "Seleccionar carátula": "Select cover art",
        "Elegir imagen de carátula": "Choose cover image",
        "Imágenes": "Images",
        "Audio": "Audio",
        "Descubrir": "Discover",
        "Suscribirse al seleccionado": "Subscribe to selected",
        "Actualizar": "Refresh",
        "Desuscribirse": "Unsubscribe",
        "Descargado": "Downloaded",
        "En cola": "Queued",
        "Iniciando…": "Starting...",
        "Descargando": "Downloading",

        # === Menú de hamburguesa ===
        "Menú principal": "Main menu",
        "Manual de usuario": "User manual",
        "Acerca de TunePod": "About TunePod",
        "Buscar actualizaciones…": "Check for updates...",
        "Buscando actualizaciones en GitHub…": "Checking for updates on GitHub...",
        "Error al buscar actualizaciones: {}": "Error checking for updates: {}",
        "Búsqueda de actualizaciones finalizada": "Update search finished",
        "Última versión disponible: {}": "Latest version available: {}",
        "{} \n\n¿Deseas abrir la página de descarga en tu navegador?": "{} \n\nDo you want to open the download page in your browser?",
        "¿Deseas abrir la página de descarga en tu navegador?": "Do you want to open the download page in your browser?",
        "Reproductor de música y gestor de iPod para Linux": "Music player and iPod manager for Linux",
        
        # === Añadir música ===
        "¿Qué quieres agregar?": "What do you want to add?",
        "Archivos de audio": "Audio files",
        "Carpeta completa": "Entire folder",
        "Añadir archivos de audio": "Add audio files",
        "Añadir carpeta de música": "Add music folder",
        "Importar lista de reproducción": "Import playlist",
        "Exportar lista a .pls": "Export playlist to .pls",
        "Listas (.pls, .m3u, .m3u8)": "Playlists (.pls, .m3u, .m3u8)",
        "Listas de reproducción (.pls)": "Playlists (.pls)",
        "Seleccionar carpeta de destino para la copia": "Select destination folder for copy",

        # === Información de canción y álbum ===
        "Información de la canción": "Song information",
        "Información del Álbum": "Album information",
        "Editar Información": "Edit information",
        "Editar Álbum": "Edit Album",
        "Canciones:": "Songs:",
        "Aplicar a todo el álbum": "Apply to entire album",

        # === Smart playlists ===
        "Nueva lista inteligente": "New smart playlist",
        "Editar «{}»": "Edit «{}»",
        "Nombre:": "Name:",
        "Reglas (todas deben cumplirse)": "Rules (all must match)",
        "+ Añadir regla": "+ Add rule",
        "Límite de duración (opcional)": "Duration limit (optional)",
        "minutos": "minutes",
        "Ej: 30": "E.g. 30",

        # === Sincronización / confirmaciones ===
        "Sincronizar al iPod": "Sync to iPod",
        "Sincronización con iPod": "Sync with iPod",
        "Sincronización selectiva al iPod": "Selective sync to iPod",
        "Solo las que ya están": "Only those already there",
        "Añadir a una lista existente:": "Add to an existing playlist:",
        "O crear una nueva lista:": "Or create a new playlist:",
        "Nombre de la nueva lista (opcional)": "New playlist name (optional)",
        "Canción actual": "Current song",
        "Canción: {}": "Song: {}",
        "{} canción(es) → ¿a qué lista?": "{} song(s) → which playlist?",

        # === Restauración ===
        "Restauración Manual de iPod": "Manual iPod Restore",
        "Selecciona el disco físico del iPod (¡ten cuidado de no elegir tu disco duro!):": "Select the iPod physical disk (be careful not to choose your hard drive!):",
        "Selecciona el modelo de tu iPod:": "Select your iPod model:",
        "Sí, borrar y restaurar": "Yes, erase and restore",

        # === Fallbacks (sin metadatos) ===
        "(Sin artista)": "(No artist)",
        "(Sin álbum)": "(No album)",
        "(sin artista)": "(no artist)",
        "(sin álbum)": "(no album)",
        "(sin título)": "(no title)",
        "(sin nombre)": "(no name)",
        "(no hay listas manuales)": "(no manual playlists)",

        # === Mensajes de Copia desde iPod ===
        "Copiando: {}/{} - {}…": "Copying: {}/{} - {}...",
        "¡Copia terminada! {} exitosas": "Copy finished! {} successful",
        ", {} omitidas (ya estaban en el PC)": ", {} skipped (already on PC)",
        ", {} errores": ", {} errors",
        "¿Añadir {} canciones a tu biblioteca?": "Add {} songs to your library?",
        "Se agregarán a la biblioteca de TunePod para que puedas reproducirlas sin el iPod conectado.\n\nSi solo estás rescatando música para un amigo, elige 'No'. Los archivos ya se habrán copiado a la carpeta que elegiste.": "They will be added to your TunePod library so you can play them without the iPod connected.\n\nIf you're just rescuing music for a friend, choose 'No'. The files will already have been copied to the folder you chose.",

        # === Nuevas traducciones para diálogos de sincronización ===
        "<b>--- MÚSICA ---</b>\nPC: {} pistas | iPod: {} pistas\nA copiar: {} | A eliminar: {}\n\n<b>--- PODCASTS ---</b>\nPC (descargados): {} | iPod: {}\nA copiar/actualizar: {} | A eliminar: {}\n\nEstadísticas actualizadas en el PC: {}\n\nEspacio necesario: {:.2f} GB | Espacio libre: {:.2f} GB": "<b>--- MUSIC ---</b>\nPC: {} tracks | iPod: {} tracks\nTo copy: {} | To delete: {}\n\n<b>--- PODCASTS ---</b>\nPC (downloaded): {} | iPod: {}\nTo copy/update: {} | To delete: {}\n\nStats updated on PC: {}\n\nSpace needed: {:.2f} GB | Space free: {:.2f} GB",
        "Ver las {} pistas que se eliminarán del iPod": "View the {} tracks that will be removed from the iPod",
        "[Podcast]": "[Podcast]",
        "[Música]": "[Music]",
        "Necesitas copiar {:.2f} GB, pero solo hay {:.2f} GB libres en el iPod.\n\nPara poder sincronizar, puedes:\n• Eliminar música del iPod.\n• Usar 'Sincronización selectiva' para elegir solo algunos artistas, listas o podcasts.": "You need to copy {:.2f} GB, but there are only {:.2f} GB free on the iPod.\n\nTo sync, you can:\n• Remove music from the iPod.\n• Use 'Selective sync' to choose only some artists, playlists, or podcasts.",
        "Enviar «{}» al iPod": "Send «{}» to iPod",
        "Episodios descargados: {}\nSe eliminarán del iPod: {} pista(s) existente(s)\nSe copiarán de nuevo: {} episodio(s)\n\nSe ordenarán de más antiguo a más nuevo por fecha real.\n¿Continuar?": "Downloaded episodes: {}\nWill be removed from iPod: {} existing track(s)\nWill be copied again: {} episode(s)\n\nThey will be ordered from oldest to newest by actual date.\nContinue?",
        "Enviando «{}» al iPod. Por favor, espera…": "Sending «{}» to iPod. Please wait...",
        "Error eliminando pistas antiguas: {}": "Error deleting old tracks: {}",
        "Error Sincronizando: {}": "Error syncing: {}",
        "Sincronizado, pero falló releer: {}": "Synced, but re-reading failed: {}",
        "«{}» sincronizado al iPod": "«{}» synced to iPod",
        "Error inesperado: {}": "Unexpected error: {}",

        # === Mensajes estáticos ===
        "0 pistas": "0 tracks",
        "Selecciona alguna canción primero": "Select a song first",
        "Selecciona exactamente una canción": "Select exactly one song",
        "Selecciona exactamente una canción del iPod": "Select exactly one song from the iPod",
        "Selecciona algo primero.": "Select something first.",
        "No hay iPod conectado.": "No iPod connected.",
        "iPod desconectado": "iPod disconnected",
        "Cola vaciada": "Queue cleared",
        "Cancelando…": "Cancelling...",
        "Sin valorar": "Not rated",
        "Shuffle activado": "Shuffle on",
        "Shuffle desactivado": "Shuffle off",
        "Repetir: desactivado": "Repeat: off",
        "Repetir: toda la lista": "Repeat: all",
        "Repetir: una canción": "Repeat: one",
        "Aleatorio activado": "Shuffle on",
        "Aleatorio desactivado": "Shuffle off",
        "No hay ninguna canción reproduciéndose": "No song is playing",
        "Solo desde la pestaña Biblioteca": "Only from the Library tab",
        "No tienes listas. Crea una primero con el botón +": "You have no playlists. Create one first with the + button",
        "Selecciona una playlist primero": "Select a playlist first",
        "La playlist está vacía": "The playlist is empty",
        "La lista está vacía, no hay nada que exportar": "The playlist is empty, nothing to export",
        "No seleccionaste nada": "You didn't select anything",
        "Ninguna de las canciones de esta playlist está en la biblioteca": "None of the songs in this playlist are in the library",
        "Las canciones seleccionadas no están en la biblioteca": "Selected songs are not in the library",
        "No hay episodios descargados de este podcast": "No downloaded episodes for this podcast",
        "Suscripción no encontrada": "Subscription not found",
        "El iPod ya está sincronizado con este podcast": "iPod is already synced with this podcast",
        "Primero conecta el iPod": "First connect the iPod",
        "Primero conecta el iPod y espera a que se detecte": "First connect the iPod and wait for it to be detected",
        "Escribe al menos Artista y Álbum para buscar": "Enter at least Artist and Album to search",
        "No se encontró información en línea.": "No information found online.",
        "La canción no tiene artista o álbum para buscar": "Song has no artist or album to search",
        "No se encontraron carátulas en iTunes ni Deezer": "No cover art found on iTunes or Deezer",
        "Error: no se pudo copiar la imagen": "Error: could not copy image",
        "No se pudo identificar el álbum.": "Could not identify the album.",
        "No se encontraron canciones para este álbum.": "No songs found for this album.",
        "No hay suficiente espacio en el iPod": "Not enough space on iPod",
        "TunePod ha detectado archivos no compatibles": "TunePod has detected incompatible files",
        "Se ha detectado un iPod sin inicializar.": "An uninitialized iPod has been detected.",
        "¿Vaciar la biblioteca?": "Clear library?",
        "¿Desuscribirse de este podcast?": "Unsubscribe from this podcast?",
        "Guardando en el iPod…": "Saving to iPod...",
        "Metadatos guardados en el iPod": "Metadata saved to iPod",
        "Metadatos guardados en la biblioteca y en los tags físicos": "Metadata saved to library and physical tags",
        "Pulsa \"Actualizar\" para cargar los episodios": "Press \"Refresh\" to load episodes",
        "Cargando episodios…": "Loading episodes...",
        "Selecciona un podcast primero": "Select a podcast first",
        "Lista inteligente (reglas automáticas)": "Smart playlist (automatic rules)",

        # === Plantillas con {} (usar _f) ===
        "{} canción(es) movida(s) arriba": "{} song(s) moved up",
        "{} canción(es) movida(s) abajo": "{} song(s) moved down",
        "Cola: {} canción(es)": "Queue: {} song(s)",
        "{} canción(es) se reproducirán a continuación": "{} song(s) will play next",
        "{} canción(es) añadida(s) a la cola": "{} song(s) added to queue",
        "{} canción(es) quitada(s) de la cola": "{} song(s) removed from queue",
        "Valoración: {}": "Rating: {}",
        "Copia hecha, pero falló releer el iPod: {}": "Copy done, but re-reading the iPod failed: {}",
        "Sincronizado, pero falló releer el iPod: {}": "Synced, but re-reading the iPod failed: {}",
        "Sincronizadas {} estadísticas (estrellas y reproducciones).": "Synced {} stats (ratings and plays).",
        "¿Eliminar la lista «{}»?": "Delete playlist «{}»?",
        "Aplicar a todo el álbum «{}» ({} canciones)": "Apply to entire album «{}» ({} songs)",
        "Álbum actualizado en {} canciones, pero falló en: {}": "Album updated on {} songs, but failed on: {}",
        "Álbum actualizado en {} canciones y tags físicos.": "Album updated on {} songs and physical tags.",
        "Información de {} aplicada. Revisa y haz clic en Guardar.": "Information from {} applied. Review and click Save.",
        "No se encontraron carátulas ({})": "No cover art found ({})",
        "Carátula aplicada a {} canciones": "Cover applied to {} songs",
        "Carátula guardada ({}): {} — {}": "Cover saved ({}): {} — {}",
        "Carátula copiada desde {}": "Cover copied from {}",
        "Canción añadida a nueva lista «{}»": "Song added to new playlist «{}»",
        "Canción añadida a «{}»": "Song added to «{}»",
        "La canción ya está en «{}»": "Song is already in «{}»",
        "{} canción(es) añadida(s) a «{}»": "{} song(s) added to «{}»",
        "Se eliminarán {} pistas de la lista.\nLos archivos de audio originales no se tocan.\nLas listas de reproducción no se eliminan.": "{} tracks will be removed from the list.\nOriginal audio files are not touched.\nPlaylists are not deleted.",
        "¿Eliminar {} elemento(s) del iPod?": "Remove {} item(s) from iPod?",
        "¿Eliminar {} canción(es) de la biblioteca?": "Remove {} song(s) from the library?",
        "{} canción(es) eliminada(s) de la biblioteca": "{} song(s) removed from library",
        "Sincronización selectiva completada: {} canciones": "Selective sync complete: {} songs",
        "Las {} canciones seleccionadas ya están en el iPod": "The {} selected songs are already on the iPod",
        "Las {} canciones ya están en el iPod": "The {} songs are already on the iPod",
        "Copiado, pero falló releer el iPod: {}": "Copied, but re-reading the iPod failed: {}",
        "Sincronizado, pero falló releer: {}": "Synced, but re-reading failed: {}",
        "Error eliminando huérfanos: {}": "Error removing orphans: {}",
        "Buscando «{}» en iTunes…": "Searching «{}» on iTunes...",
        "{} resultados": "{} results",
        "«{}» ya estaba suscrito": "«{}» was already subscribed",
        "Suscrito a «{}»": "Subscribed to «{}»",
        "iPod cargado: {} canciones, {} playlists": "iPod loaded: {} songs, {} playlists",
        "Iniciando restauración ({}):": "Starting restore ({}):",
        "No se pudo preparar ninguna canción para copiar": "Could not prepare any song to copy",
        "Buscando carátulas en iTunes y Deezer…": "Searching cover art on iTunes and Deezer...",
        "No se pudo identificar el dispositivo físico.": "Could not identify physical device.",
        "Reproducción detenida para expulsar el iPod…": "Playback stopped to eject iPod...",
        "Expulsión normal bloqueada. Pidiendo permisos...": "Normal eject blocked. Requesting permissions...",
        "El nombre no puede estar vacío": "Name cannot be empty",
        "Selecciona uno o más episodios (Ctrl+clic o Shift+clic)": "Select one or more episodes (Ctrl+click or Shift+click)",
        "Conversión lista. Continuando sincronización…": "Conversion done. Continuing sync...",
        "Buscando coincidencias para sincronizar estadísticas…": "Looking for matches to sync stats...",
        "Sincronización automática activada": "Auto-sync enabled",
        "Sincronización automática desactivada": "Auto-sync disabled",
        "Sincronización automática iniciando…": "Auto-sync starting...",
        "Sincronización completada. Releyendo iPod…": "Sync complete. Re-reading iPod...",
        "Iniciando sincronización…": "Starting sync...",
        "Restauración cancelada o fallida.": "Restore cancelled or failed.",
        "La lista está vacía o no tiene canciones para reproducir.": "Playlist is empty or has no playable songs.",
        "No se seleccionó lista ni se creó una nueva": "No playlist selected or created",
        "iPod conectado. Iniciando sincronización automática en 3 segundos…": "iPod connected. Starting auto-sync in 3 seconds...",
        "Esta pista no tiene ruta física en el iPod.": "This track has no physical path on the iPod.",

        # === Traducciones varias añadidas con AST ===
        "<b><span size='large'>—</span></b>": "<b><span size='large'>—</span></b>",
        "<b><span size='x-large'>Artista</span></b>": "<b><span size='x-large'>Artist</span></b>",
        "<b><span size='x-large'>Álbum</span></b>": "<b><span size='x-large'>Album</span></b>",
        "<b>Límite de duración (opcional)</b>": "<b>Duration limit (optional)</b>",
        "<b>No conectado</b>": "<b>Not connected</b>",
        "<b>Reglas (todas deben cumplirse)</b>": "<b>Rules (all must match)</b>",
        "<b>¿Qué quieres agregar?</b>": "<b>What do you want to add?</b>",
        "<i>Selecciona una playlist</i>": "<i>Select a playlist</i>",
        "<span size='medium'>—</span>": "<span size='medium'>—</span>",
        "<span size='small'></span>": "<span size='small'></span>",
        "<span size='small'>—</span>": "<span size='small'>—</span>",
        "Alternar Modo Oscuro": "Toggle Dark Mode",
        "Buscando coincidencias en el iPod…": "Searching for matches on the iPod...",
        "Copia terminada. Releyendo iPod y sincronizando playlist…": "Copy finished. Re-reading iPod and syncing playlist...",
        "Enviando podcast al iPod…": "Sending podcast to iPod...",
        "Nada seleccionado": "Nothing selected",
        "No se pudo calcular el espacio": "Could not calculate space",
        "Nueva lista inteligente (con reglas)": "New smart playlist (with rules)",
        "Selecciona un podcast": "Select a podcast",
        "Valorar solo desde la vista Canciones": "Rate only from the Songs view",
        "↑ Mover arriba": "↑ Move up",
        "↓ Mover abajo": "↓ Move down",
        "🔍 Buscar información en línea…": "🔍 Search info online...",
        "🖼️ Buscar carátula…": "🖼️ Search cover art...",
        "Desconocida": "Unknown",
        "Error al sincronizar playlist: {}": "Error syncing playlist: {}",
        "«{}» sincronizada al iPod ({} pistas). Backup: {}": "«{}» synced to iPod ({} tracks). Backup: {}",
        "Metadatos guardados, pero no se pudieron escribir los tags en: {}": "Metadata saved, but could not write tags to: {}",
        "Álbum actualizado en {} canciones, pero falló en: {}": "Album updated on {} songs, but failed on: {}",
        "Información de {} aplicada. Revisa y haz clic en Guardar.": "Information from {} applied. Review and click Save.",
        "Carátula copiada desde {}": "Cover copied from {}",
        "No se encontraron carátulas ({})": "No cover art found ({})",

        # === Faltantes detectadas en las capturas ===
        "Mostrando todos los álbumes": "Showing all albums",
        "iPod ({} canciones)": "iPod ({} songs)",
        "El iPod se ha restaurado, pero su base de datos está vacía.\n¿Deseas inicializarlo ahora para poder añadir música?": "The iPod has been restored, but its database is empty.\nDo you want to initialize it now to add music?",

        # === Faltantes de la vista de iPod y Artistas ===
        "Mostrando todos los álbumes": "Showing all albums",
        "({} canciones)": "({} songs)",

        # === Segunda pasada (f-strings y textos sueltos) ===
        "{} pistas": "{} tracks",
        "{}/{} pistas": "{}/{} tracks",
        "Lista «{}»: {}/{} pistas": "Playlist «{}»: {}/{} tracks",
        "{} pistas (todas ya estaban en la lista)": "{} tracks (all were already in the list)",
        "<span size='small' foreground='#888888'>{} álbum(es) · {} canciones</span>": "<span size='small' foreground='#888888'>{} album(s) · {} songs</span>",

        # === Faltantes bloque 5001-6000 ===
        "Importando 0/{}": "Importing 0/{}",
        " (saltando {} ya importadas)": " (skipping {} already imported)",
        "{} episodio(s) descargado(s). Pulsa 'Actualizar' para buscar nuevos en línea.": "{} downloaded episode(s). Press 'Refresh' to look for new ones online.",
        "No hay episodios descargados. Pulsa 'Actualizar' para buscarlos en línea.": "No downloaded episodes. Press 'Refresh' to look for them online.",
        "Buscando episodios nuevos en línea… (los descargados ya se muestran)": "Looking for new episodes online... (downloaded ones are already shown)",
        "Sin conexión o feed inaccesible. Mostrando {} episodio(s) descargado(s) localmente.": "No connection or feed unreachable. Showing {} locally downloaded episode(s).",

        # === Faltantes bloque 6001-7000 ===
        "[Podcast] {}": "[Podcast] {}",
        "Podcast": "Podcast",
        ", {} ya descargados": ", {} already downloaded",
        "Desconocido": "Unknown",
        "iPod 1ª Generación": "iPod 1st Generation",
        "iPod 2ª Generación": "iPod 2nd Generation",
        "iPod 3ª Generación": "iPod 3rd Generation",
        "iPod 4ª Generación (Monocromático)": "iPod 4th Generation (Monochrome)",
        "iPod Photo (4ª Gen Color)": "iPod Photo (4th Gen Color)",
        "iPod Mini 1ª Gen": "iPod Mini 1st Gen",
        "iPod Mini 2ª Gen": "iPod Mini 2nd Gen",
        "Falta el archivo de firmware para {}.": "Missing firmware file for {}.",
        "El programa esperaba encontrar:\n{}": "The program expected to find:\n{}",
        "[Maestra] {}": "[Master] {}",
        "[Smart] {}": "[Smart] {}",

        # === Faltantes bloque 7001-8000 ===
        "iPod detectado en {}, leyendo…": "iPod detected at {}, reading...",
        "Artista Desconocido": "Unknown Artist",
        "Álbum Desconocido": "Unknown Album",
        "Pista": "Track",
        "Convirtiendo {} archivos a ALAC…": "Converting {} files to ALAC...",

        # === Faltantes bloque 8001-9000 ===
        "¿Eliminarlos PERMANENTEMENTE del disco?\n\nSi eliges 'No', desaparecerán de la biblioteca de la aplicación pero los archivos seguirán existiendo en el disco.": "Delete them PERMANENTLY from disk?\n\nIf you choose 'No', they will disappear from the application's library but the files will still exist on disk.",
        "{} archivo(s) siguen en disco": "{} file(s) still on disk",
        "{} archivo(s) eliminados permanentemente": "{} file(s) permanently deleted",
        "Error Sincronizando al iPod: {}": "Error syncing to iPod: {}",
        "Error releyendo iPod: {}": "Error re-reading iPod: {}",
        "Error eliminando podcasts: {}": "Error deleting podcasts: {}",
        "<span foreground='red'><b>¡No cabe!</b> Se necesitan {:.2f} GB, hay {:.2f} GB libres.</span>": "<span foreground='red'><b>Doesn't fit!</b> {:.2f} GB needed, {:.2f} GB free.</span>",

        # === Faltantes bloque 9001-final ===
        "Enviando: {}": "Sending: {}",
        "Error al enviar al iPod: {}": "Error sending to iPod: {}",

        # === Tercera pasada (f-strings y cabeceras) ===
        "Reproduciendo: {} — {}": "Playing: {} — {}",
        "Reproduciendo: {}": "Playing: {}",

        # === Quinta pasada (iPod y Podcasts) ===
        "{} canciones · {} listas": "{} songs · {} playlists",
        "{} GB usados · {} GB libres\nTotal: {} GB": "{} GB used · {} GB free\nTotal: {} GB",
        "<b>Conectado</b>": "<b>Connected</b>",
        "Iniciando restauración ({})…": "Starting restore ({})...",

        # === Sexta pasada (restauración) ===
        "Estás a punto de BORRAR COMPLETAMENTE el iPod en:": "You are about to COMPLETELY ERASE the iPod at:",
        "Se perderán TODAS las canciones y configuraciones.": "ALL songs and settings will be lost.",
        "¿Estás absolutamente seguro de que {} es tu iPod?": "Are you absolutely sure {} is your iPod?",
        "📌 NOTA IMPORTANTE: Tu iPod debe estar en 'Modo Disco'.": "📌 IMPORTANT NOTE: Your iPod must be in 'Disk Mode'.",
        "⚠️ ATENCIÓN (Requiere FireWire):": "⚠️ WARNING (Requires FireWire):",
        "Por diseño del hardware, esta generación de iPod requiere un cargador Firewire para completar el proceso de restauración de firmware. Procede sólo si cuentas con uno, de lo contrario el iPod quedará en modo de recuperación al desconectarlo.": "By hardware design, this iPod generation requires a FireWire charger to complete the firmware restore process. Proceed only if you have one, otherwise the iPod will be left in recovery mode when you disconnect it.",
        "⚠️ ADVERTENCIA: RESTAURACIÓN COMPLETA ({})": "⚠️ WARNING: FULL RESTORE ({})",

        # === Séptima pasada (sync selectiva) ===
        "Seleccionado: {} canciones, {} listas, {} podcasts": "Selected: {} songs, {} playlists, {} podcasts",
        "iPod: {} GB usados / {} GB libres. ": "iPod: {} GB used / {} GB free. ",
        "Selección: {} GB.": "Selection: {} GB.",

        # === Novena pasada (ventanas info) ===
        "{} archivo(s) no se pudieron mover a la papelera": "{} file(s) could not be moved to the trash",
        "Se encontraron {} archivos (FLAC, OGG, etc.) que el iPod no puede reproducir.\n¿Deseas convertirlos automáticamente a ALAC (M4A sin pérdida) para poder enviarlos?": "{} files were found (FLAC, OGG, etc.) that the iPod cannot play.\nDo you want to convert them automatically to ALAC (M4A lossless) so they can be sent?",

        # === Nuevas cadenas de sincronización y espejo ===
        "<b>Sincronizar «{}» al iPod</b>": "<b>Sync «{}» to iPod</b>",
        "<b>{}</b> de <b>{}</b> canciones están ya en el iPod.\n<b>{}</b> no están y se copiarán ahora.": "<b>{}</b> of <b>{}</b> songs are already on the iPod.\n<b>{}</b> are not and will be copied now.",
        "Las <b>{}</b> canciones ya están en el iPod.\nSe actualizarán los metadatos y tiempos de inicio que hayan cambiado.": "The <b>{}</b> songs are already on the iPod.\nMetadata and start times that have changed will be updated.",
        "<span size='small'>A copiar: {}</span>": "<span size='small'>To copy: {}</span>",
        "<span foreground='#c06000'>Las canciones nuevas se añadirán a la biblioteca del iPod y a esta playlist.</span>": "<span foreground='#c06000'>New songs will be added to the iPod library and to this playlist.</span>",
        "Ver las {} canciones a copiar": "View the {} songs to copy",
        "  … y {} más": "  … and {} more",
        "<span size='small'>La playlist en el iPod se borrará y se recreará desde cero. Las canciones que ya estaban y tengan metadatos o tiempos de inicio distintos se actualizarán. Es idempotente: sincronizar varias veces no duplica canciones.</span>": "<span size='small'>The playlist on the iPod will be deleted and recreated from scratch. Songs that were already there and have different metadata or start times will be updated. It is idempotent: syncing multiple times does not duplicate songs.</span>",
        "Eliminando {} canciones antiguas…": "Deleting {} old songs...",
        "Actualizando inicio en {} canciones…": "Updating start time on {} songs...",
        "Playlist OK, pero error en inicio: {}": "Playlist OK, but error on start time: {}",
        "Playlist e inicio actualizados ({} canciones)": "Playlist and start times updated ({} songs)",
        "Sincronizando selectiva: {} canciones y {} podcasts…": "Selective syncing: {} songs and {} podcasts...",
        "Eliminando {} canciones con inicio cambiado…": "Deleting {} songs with changed start time...",
        "Eliminando {} episodios antiguos…": "Deleting {} old episodes...",
        ", {} inicios actualizados": ", {} start times updated",
        "Enviando {} canciones al iPod": "Sending {} songs to iPod",
        ", recopiando {} con inicio cambiado": ", recopying {} with changed start time",
        " ({} ya estaban)…": " ({} were already there)...",
        "Eliminando {} antiguas…": "Deleting {} old ones...",
        " y recopiadas {} con inicio actualizado": " and recopied {} with updated start time",

        # === Plantillas finales ===
        "Lista «{}» creada": "Playlist «{}» created",
        "Lista «{}» reordenada": "Playlist «{}» reordered",
        "Lista «{}» actualizada": "Playlist «{}» updated",
        "Reproduciendo toda la biblioteca ({} canciones)": "Playing entire library ({} songs)",
        "Reproduciendo lista «{}» ({} canciones)": "Playing playlist «{}» ({} songs)",
        "{} lista(s) importada(s)": "{} playlist(s) imported",
        " — {} error(es)": " — {} error(s)",
        "Reproduciendo desde el iPod: {}": "Playing from iPod: {}",
        "Reproduciendo": "Playing",
        "Nuevo archivo detectado: {}": "New file detected: {}",
        "Nueva carpeta detectada e importada: {}": "New folder detected and imported: {}",
        "{} episodios ({} descargados)": "{} episodes ({} downloaded)",
        "Nada que descargar ({} ya descargados)": "Nothing to download ({} already downloaded)",
        "{} en cola": "{} queued",
        "{} en cola, {} ya descargados": "{} queued, {} already downloaded",
        "En cola: {} restante(s). Descargando: {}": "Queued: {} remaining. Downloading: {}",
        "Error: {}": "Error: {}",
        "{}% ({} / {})": "{}% ({} / {})",
        "Descargando {}%": "Downloading {}%",
        "Descargando: {}": "Downloading: {}",
        "Descargando ({})": "Downloading ({})",
        "Copiando {} canciones al PC…": "Copying {} songs to PC...",
        "¡Copia terminada! {} exitosas, {} errores.": "Copy finished! {} successful, {} errors.",
        "Importando 0/{}": "Importing 0/{}",
        " (saltando {} ya importadas)": " (skipping {} already imported)",
        "Importando {}/{}": "Importing {}/{}",
        "Importando {} pistas…": "Importing {} tracks...",
        "Buscando coincidencias en el iPod ({} canciones)…": "Looking for matches on iPod ({} songs)...",
        "Calculando diferencias entre PC y iPod…": "Calculating differences between PC and iPod...",
        "Eliminando {} pistas del iPod…": "Deleting {} tracks from iPod...",
        "Sincronizando {} pistas…": "Syncing {} tracks...",
        "Sincronizando {} episodios…": "Syncing {} episodes...",
        "Actualizando orden de {} podcasts…": "Updating order of {} podcasts...",
        "Sincronizando: {}": "Syncing: {}",
        "<b>{}</b> resultados en {}. Elige una carátula:": "<b>{}</b> results on {}. Choose a cover:",
        " ({} errores)": " ({} errors)",
        "Buscando «{} - {}» en la web…": "Searching «{} - {}» on the web...",
        "Mostrando discos de: {}": "Showing discs by: {}",
        "Reproducir todo del artista": "Play all by artist",
        "No hay artista seleccionado": "No artist selected",
        "Este artista no tiene canciones en la biblioteca": "This artist has no songs in the library",
        "Reproduciendo discografía de {} ({} canciones)": "Playing discography of {} ({} songs)",
        "Expulsando iPod…": "Ejecting iPod...",
        "iPod expulsado. Puedes desconectarlo con seguridad.": "iPod ejected. You can safely disconnect it.",
        "Archivo no encontrado en el iPod: {}": "File not found on iPod: {}",
        "Error convirtiendo ruta a URI: {}": "Error converting path to URI: {}",
        "Primero conecta el iPod y pulsa 'Buscar iPod' en la pestaña iPod": "First connect the iPod and press 'Find iPod' in the iPod tab",
        "Error al expulsar: {}": "Error ejecting: {}",
        "Error al copiar: {}": "Error copying: {}",
        "Error al sincronizar: {}": "Error syncing: {}",
        "Error leyendo iPod: {}": "Error reading iPod: {}",
        "Error al hacer backup: {}. Abortando.": "Error making backup: {}. Aborting.",
        "Error al inicializar: {}": "Error initializing: {}",
        "iPod inicializado. Releyendo…": "iPod initialized. Re-reading...",
        "Inicializando iPod…": "Initializing iPod...",
        "Error al borrar: {}": "Error deleting: {}",
        "{} elemento(s) eliminados": "{} item(s) removed",
        "Se borrarán de la base de datos y del disco del iPod.": "They will be deleted from the database and the iPod disk.",
        "Se eliminará de la lista de suscripciones.\nLos episodios ya descargados en ~/Podcasts no se tocan.": "It will be removed from subscriptions.\nAlready downloaded episodes in ~/Podcasts are not touched.",
        "Se elimina solo la lista. Las canciones permanecen en tu biblioteca.": "Only the playlist is deleted. Songs remain in your library.",
        "Las canciones desaparecerán de la biblioteca y de todas las listas.\nLos archivos de audio se enviarán a la papelera del sistema, por lo que podrás recuperarlos si te equivocas.": "Songs will disappear from the library and from all playlists.\nAudio files will be sent to the system trash, so you can recover them if you made a mistake.",
        "El iPod se ha restaurado, pero su base de datos está vacía.\n¿Deseas inicializarlo ahora para poder añadir música?": "The iPod has been restored, but its database is empty.\nDo you want to initialize it now to add music?",

        # ============================================================
        # === ADICIONES: cadenas que estaban hardcodeadas sin traducir ===
        # ============================================================

        # Metadata MPRIS
        "Ninguna canción": "Nothing playing",

        # Tooltip del botón Importar de la sidebar
        "Importar .pls, .m3u o .m3u8": "Import .pls, .m3u or .m3u8",

        # Mensajes de sincronización con iPod (por si convertís los f-strings a _f)
        "Error backup: {}. Abortando.": "Backup error: {}. Aborting.",
        "Aviso: {} canciones no se pudieron identificar tras la copia. Sincronizando solo las {} encontradas.": "Warning: {} songs could not be identified after the copy. Syncing only the {} found.",
        "Todas las canciones identificadas. Sincronizando «{}» ({} pistas)…": "All songs identified. Syncing «{}» ({} tracks)...",
        "Sincronizando «{}» al iPod ({} pistas)…": "Syncing «{}» to iPod ({} tracks)...",

        # === Manual de usuario completo ===
        (
            "¡Bienvenido a TunePod!\n\n"
            "TunePod es tu centro de música y iPod para Linux. Aquí tienes una guía rápida de todo lo que puedes hacer:\n\n"
            "=== BIBLIOTECA DE MÚSICA ===\n"
            "• Añadir música: Usa el botón 'Agregar música' para importar archivos individuales o carpetas enteras.\n"
            "• Organización: Explora tu música por Artistas, Álbumes o Canciones.\n"
            "• Listas de reproducción: Crea listas manuales o listas 'inteligentes' basadas en reglas (ej. valoración > 4 estrellas).\n"
            "• Búsqueda: Usa la barra superior para encontrar canciones al instante.\n\n"
            "=== REPRODUCCIÓN ===\n"
            "• Controles: Play/Pausa, Siguiente/Anterior, Aleatorio y Repetir.\n"
            "• Cola de reproducción: Añade canciones a la cola para escucharlas después.\n"
            "• Letras: Pulsa 'Mostrar letra' para buscar la letra de la canción actual en internet.\n"
            "• Notificaciones: Recibirás notificaciones de escritorio con la carátula al cambiar de canción.\n\n"
            "=== METADATOS Y CARÁTULAS ===\n"
            "• Edición: Haz clic derecho en una canción o álbum y selecciona 'Información' para editar título, artista, etc.\n"
            "• Buscar carátulas: Usa el botón 'Buscar carátula' para descargar arte desde iTunes o Deezer.\n"
            "• Aplicar a todo el álbum: Al editar un álbum, puedes aplicar los cambios a todas sus canciones de golpe.\n\n"
            "=== GESTIÓN DEL IPOD ===\n"
            "• Conexión: Conecta tu iPod por USB y TunePod lo detectará automáticamente.\n"
            "• Sincronización: Usa 'Sincronización global' para mantener tu iPod idéntico a tu PC, o 'Sincronización selectiva' para elegir qué enviar.\n"
            "• Exploración: Haz clic en 'Ver contenido' para examinar los archivos que ya están en el iPod.\n"
            "• Copiar al PC: Puedes extraer música de tu iPod a tu computadora.\n"
            "• Restaurar: Si tu iPod falla, usa 'Restaurar Firmware' (requiere poner el ipod en modo disco, para los modelos de primera a cuarta generación, incluyendo iPod Photo, se requiere un cargador firewire, ).\n\n"
            "=== PODCASTS ===\n"
            "• Descubrir: Busca podcasts por nombre en la pestaña Podcasts.\n"
            "• Suscripciones: Suscríbete y descarga episodios con un solo clic.\n"
            "• Enviar al iPod: Los episodios descargados se pueden transferir directamente a tu iPod.\n\n"
            "=== PERSONALIZACIÓN ===\n"
            "• Modo oscuro: Usa el botón de la luna en la barra superior.\n"
            "• Actualizaciones: Usa el menú (☰) para comprobar si hay nuevas versiones de TunePod.\n"
        ): (
            "Welcome to TunePod!\n\n"
            "TunePod is your music and iPod hub for Linux. Here is a quick guide to everything you can do:\n\n"
            "=== MUSIC LIBRARY ===\n"
            "• Adding music: Use the 'Add music' button to import individual files or entire folders.\n"
            "• Organization: Browse your music by Artists, Albums, or Songs.\n"
            "• Playlists: Create manual playlists or rule-based 'smart' playlists (e.g. rating > 4 stars).\n"
            "• Search: Use the top bar to find songs instantly.\n\n"
            "=== PLAYBACK ===\n"
            "• Controls: Play/Pause, Next/Previous, Shuffle, and Repeat.\n"
            "• Playback queue: Add songs to the queue to listen to them later.\n"
            "• Lyrics: Click 'Show lyrics' to search for the current song's lyrics online.\n"
            "• Notifications: You'll receive desktop notifications with cover art when the song changes.\n\n"
            "=== METADATA AND COVER ART ===\n"
            "• Editing: Right-click on a song or album and select 'Information' to edit title, artist, etc.\n"
            "• Search cover art: Use the 'Search cover art' button to download art from iTunes or Deezer.\n"
            "• Apply to entire album: When editing an album, you can apply changes to all its songs at once.\n\n"
            "=== IPOD MANAGEMENT ===\n"
            "• Connection: Connect your iPod via USB and TunePod will detect it automatically.\n"
            "• Sync: Use 'Global sync' to keep your iPod identical to your PC, or 'Selective sync' to choose what to send.\n"
            "• Browsing: Click 'View content' to inspect files already on the iPod.\n"
            "• Copy to PC: You can extract music from your iPod to your computer.\n"
            "• Restore: If your iPod fails, use 'Restore Firmware' (requires putting the iPod in disk mode; for first through fourth generation models, including iPod Photo, a FireWire charger is required).\n\n"
            "=== PODCASTS ===\n"
            "• Discover: Search for podcasts by name in the Podcasts tab.\n"
            "• Subscriptions: Subscribe and download episodes with a single click.\n"
            "• Send to iPod: Downloaded episodes can be transferred directly to your iPod.\n\n"
            "=== CUSTOMIZATION ===\n"
            "• Dark mode: Use the moon button in the top bar.\n"
            "• Updates: Use the menu (☰) to check for new versions of TunePod.\n"
        ),
    },
    "es": {}
}

def _(text):
    if LANG == "es":
        return text
    return TRANSLATIONS["en"].get(text, text)

def _f(template, *args, **kwargs):
    """Traduce una plantilla y la formatea con los argumentos dados."""
    return _(template).format(*args, **kwargs)
