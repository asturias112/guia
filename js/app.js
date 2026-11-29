/* SEPA Guía — app de consulta rápida.
   Todo el contenido vive en data/: indice.json define categorías y fichas,
   y cada ficha es un JSON con bloques (texto, pasos, lista, tabla, imagen, aviso).
   Para añadir contenido no hace falta tocar este fichero. */
(function () {
  'use strict';

  var VERSION = '0.5.0';
  var vista = document.getElementById('vista');
  var migas = document.getElementById('migas');
  var buscar = document.getElementById('buscar');
  var btnAtras = document.getElementById('btn-atras');
  var estadoRed = document.getElementById('estado-red');

  var indice = null;          // data/indice.json
  var fichas = {};            // caché de fichas cargadas: ruta -> objeto
  var textoBusqueda = {};     // ruta -> texto plano para buscar

  document.getElementById('version').textContent = 'v' + VERSION;

  /* ---------- utilidades ---------- */
  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }
  // Negrita sencilla con **texto** dentro de los textos de las fichas
  function fmt(s) { return esc(s).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>'); }
  function norm(s) {
    return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  }
  function getJSON(url) {
    return fetch(url, { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) throw new Error(url + ' → ' + r.status);
      return r.json();
    });
  }
  function etiqueta(estado) {
    if (!estado) return '';
    var txt = { pendiente: 'Pendiente', borrador: 'Borrador', vigente: 'Vigente' }[estado] || estado;
    return '<span class="etq ' + esc(estado) + '">' + esc(txt) + '</span>';
  }
  function buscarCategoria(id) {
    return indice.categorias.filter(function (c) { return c.id === id; })[0];
  }
  function buscarItem(cat, id) {
    return (cat.items || []).filter(function (i) { return i.id === id; })[0];
  }

  /* ---------- render de bloques ---------- */
  function renderBloque(b) {
    var h = b.titulo ? '<h2>' + esc(b.titulo) + '</h2>' : '';
    switch (b.tipo) {
      case 'texto':
        return '<section class="bloque">' + h +
          [].concat(b.texto || []).map(function (p) { return '<p>' + fmt(p) + '</p>'; }).join('') +
          '</section>';
      case 'aviso':
        return '<section class="bloque aviso' + (b.nivel === 'critico' ? ' critico' : '') + '">' +
          (b.titulo ? '<strong>' + esc(b.titulo) + '</strong>' : '') +
          [].concat(b.texto || []).map(function (p) { return '<p>' + fmt(p) + '</p>'; }).join('') +
          '</section>';
      case 'pasos':
        return '<section class="bloque">' + h + '<ol class="pasos">' +
          (b.pasos || []).map(function (p) { return '<li>' + fmt(p) + '</li>'; }).join('') +
          '</ol></section>';
      case 'lista':
        return '<section class="bloque">' + h + '<ul class="lista">' +
          (b.elementos || []).map(function (p) { return '<li>' + fmt(p) + '</li>'; }).join('') +
          '</ul></section>';
      case 'tabla':
        return '<section class="bloque">' + h + '<div class="tabla-envoltura"><table><thead><tr>' +
          (b.columnas || []).map(function (c) { return '<th>' + esc(c) + '</th>'; }).join('') +
          '</tr></thead><tbody>' +
          (b.filas || []).map(function (f) {
            return '<tr>' + f.map(function (c) { return '<td>' + fmt(c) + '</td>'; }).join('') + '</tr>';
          }).join('') +
          '</tbody></table></div></section>';
      case 'imagen':
        return '<section class="bloque">' + h + '<figure class="esquema">' +
          '<img src="' + esc(b.src) + '" alt="' + esc(b.alt || b.titulo || 'Esquema') + '" loading="lazy" data-zoom>' +
          (b.pie ? '<figcaption>' + fmt(b.pie) + '</figcaption>' : '') +
          '</figure></section>';
      case 'indicativos':
        return '<section class="bloque">' + h + '<div class="ind-lista">' + (b.items || []).map(function (it) {
          return '<div class="ind">' +
            (it.img ? '<img class="ind-img" src="' + esc(it.img) + '" alt="">' : '') +
            '<div class="ind-txt"><div class="ind-cod">' + esc(it.codigo) + '</div>' +
            '<div class="ind-quien">' + esc(it.quien) + '</div>' +
            (it.texto ? '<div class="ind-desc">' + fmt(it.texto) + '</div>' : '') + '</div></div>';
        }).join('') + '</div></section>';
      case 'fases':
        return '<section class="fases">' + (b.fases || []).map(function (f, i, todas) {
          return '<div class="fase">' +
            '<div class="fase-cab"><span class="fase-n">' + esc(f.n) + '</span><span class="fase-tit">' + esc(f.titulo) + '</span></div>' +
            '<div class="pasos-fase">' + (f.pasos || []).map(function (p) {
              var dot = /^dotaci/i.test(p.quien);
              return '<div class="paso' + (dot ? ' dotacion' : ' mando') + '">' +
                '<div class="paso-quien">' + esc(p.quien) + '</div>' +
                '<div class="paso-tit">' + (p.n != null ? '<span class="paso-n">' + esc(p.n) + '</span>' : '') + esc(p.titulo) + '</div>' +
                '<ul>' + (p.puntos || []).map(function (t) { return '<li>' + fmt(t) + '</li>'; }).join('') + '</ul>' +
                '</div>';
            }).join('') + '</div></div>' +
            (i < todas.length - 1 ? '<div class="fase-flecha" aria-hidden="true">▼</div>' : '');
        }).join('') + '</section>';
      case 'pendiente':
        return '<div class="pendiente-caja">' + fmt(b.texto || 'Contenido pendiente de cargar.') + '</div>';
      default:
        return '';
    }
  }

  function textoPlanoFicha(f) {
    var partes = [f.titulo, f.descripcion];
    (f.bloques || []).forEach(function (b) {
      partes.push(b.titulo);
      partes = partes.concat(b.texto || [], b.pasos || [], b.elementos || [], b.columnas || [], b.pie || '');
      (b.filas || []).forEach(function (fila) { partes = partes.concat(fila); });
      (b.items || []).forEach(function (it) { partes = partes.concat(it.codigo, it.quien, it.texto); });
      (b.fases || []).forEach(function (f) {
        partes.push(f.titulo);
        (f.pasos || []).forEach(function (p) { partes = partes.concat(p.quien, p.titulo, p.puntos || []); });
      });
    });
    return norm(partes.join(' '));
  }

  /* ---------- vistas ---------- */
  function ponerMigas(lista) {
    migas.innerHTML = lista.map(function (m, i) {
      var sep = i ? '<span class="sep">›</span>' : '';
      return sep + (m.href ? '<a href="' + m.href + '">' + esc(m.txt) + '</a>' : '<span>' + esc(m.txt) + '</span>');
    }).join('');
  }

  function tarjeta(href, ico, nom, des, estado, grande) {
    return '<a class="tarjeta' + (grande ? ' grande' : '') + '" href="' + href + '">' +
      '<span class="ico">' + (/\.(svg|png|jpg|webp)$/i.test(ico || '')
        ? '<img src="' + esc(ico) + '" alt="">' : esc(ico || '•')) + '</span>' +
      '<span class="txt"><span class="nom">' + esc(nom) + etiqueta(estado) + '</span>' +
      (des ? '<span class="des">' + esc(des) + '</span>' : '') + '</span>' +
      '<span class="flecha">›</span></a>';
  }

  function vistaInicio() {
    ponerMigas([]);
    btnAtras.hidden = true;
    vista.innerHTML = '<div class="rejilla">' + indice.categorias.map(function (c) {
      return tarjeta('#/c/' + c.id, c.icono, c.titulo, c.descripcion, null, true);
    }).join('') + '</div>';
  }

  function vistaCategoria(cat) {
    ponerMigas([{ txt: 'Inicio', href: '#/' }, { txt: cat.titulo }]);
    btnAtras.hidden = false;
    vista.innerHTML = '<h1 class="titulo">' + esc(cat.titulo) + '</h1>' +
      (cat.descripcion ? '<p class="sub">' + esc(cat.descripcion) + '</p>' : '') +
      '<div class="rejilla">' + (cat.items || []).map(function (it) {
        return tarjeta('#/i/' + cat.id + '/' + it.id, it.icono || cat.icono, it.titulo, it.descripcion, it.estado);
      }).join('') + '</div>';
  }

  function vistaFicha(cat, it) {
    ponerMigas([{ txt: 'Inicio', href: '#/' }, { txt: cat.titulo, href: '#/c/' + cat.id }, { txt: it.titulo }]);
    btnAtras.hidden = false;
    vista.innerHTML = '<p class="cargando">Cargando…</p>';
    cargarFicha(it.archivo).then(function (f) {
      vista.innerHTML = '<h1 class="titulo">' + esc(f.titulo || it.titulo) + etiqueta(f.estado || it.estado) + '</h1>' +
        (f.descripcion ? '<p class="sub">' + fmt(f.descripcion) + '</p>' : '') +
        (f.bloques || []).map(renderBloque).join('') +
        (f.fuente ? '<p class="fuente">Fuente: ' + fmt(f.fuente) + '</p>' : '') +
        (f.actualizado ? '<p class="fuente">Actualizado: ' + esc(f.actualizado) + '</p>' : '');
    }).catch(function (e) {
      vista.innerHTML = '<p class="vacio">No se pudo cargar esta ficha.<br><small>' + esc(e.message) + '</small></p>';
    });
  }

  function cargarFicha(ruta) {
    if (fichas[ruta]) return Promise.resolve(fichas[ruta]);
    return getJSON(ruta).then(function (f) {
      fichas[ruta] = f;
      textoBusqueda[ruta] = textoPlanoFicha(f);
      return f;
    });
  }

  /* ---------- búsqueda ---------- */
  var todasCargadas = null;
  function cargarTodas() {
    if (!todasCargadas) {
      var ps = [];
      indice.categorias.forEach(function (c) {
        (c.items || []).forEach(function (it) { ps.push(cargarFicha(it.archivo).catch(function () {})); });
      });
      todasCargadas = Promise.all(ps);
    }
    return todasCargadas;
  }

  function vistaBusqueda(q) {
    var nq = norm(q).trim();
    if (!nq) { router(); return; }
    ponerMigas([{ txt: 'Inicio', href: '#/' }, { txt: 'Búsqueda' }]);
    btnAtras.hidden = false;
    cargarTodas().then(function () {
      var terminos = nq.split(/\s+/);
      var res = [];
      indice.categorias.forEach(function (c) {
        (c.items || []).forEach(function (it) {
          var hay = norm(it.titulo + ' ' + (it.descripcion || '') + ' ' + c.titulo) + ' ' + (textoBusqueda[it.archivo] || '');
          if (terminos.every(function (t) { return hay.indexOf(t) !== -1; })) res.push({ c: c, it: it });
        });
      });
      if (buscar.value.trim() === '') return;
      vista.innerHTML = '<h1 class="titulo">Resultados</h1>' + (res.length
        ? '<div class="rejilla">' + res.map(function (r) {
            return tarjeta('#/i/' + r.c.id + '/' + r.it.id, r.it.icono || r.c.icono, r.it.titulo, r.c.titulo, r.it.estado);
          }).join('') + '</div>'
        : '<p class="vacio">Sin resultados para «' + esc(q) + '».</p>');
    });
  }

  /* ---------- router ---------- */
  function router() {
    if (!indice) return;
    var partes = location.hash.replace(/^#\/?/, '').split('/').filter(Boolean);
    window.scrollTo(0, 0);
    if (partes[0] === 'c') {
      var cat = buscarCategoria(partes[1]);
      if (cat) return vistaCategoria(cat);
    } else if (partes[0] === 'i') {
      var c2 = buscarCategoria(partes[1]);
      var it = c2 && buscarItem(c2, partes[2]);
      if (it) return vistaFicha(c2, it);
    }
    vistaInicio();
  }

  window.addEventListener('hashchange', function () { buscar.value = ''; router(); });
  btnAtras.addEventListener('click', function () {
    if (history.length > 1) history.back(); else location.hash = '#/';
  });

  var temporizador;
  buscar.addEventListener('input', function () {
    clearTimeout(temporizador);
    temporizador = setTimeout(function () { vistaBusqueda(buscar.value); }, 180);
  });

  // Zoom de esquemas a pantalla completa
  vista.addEventListener('click', function (e) {
    var img = e.target.closest('img[data-zoom]');
    if (!img) return;
    var v = document.createElement('div');
    v.className = 'visor';
    v.innerHTML = '<img src="' + esc(img.getAttribute('src')) + '" alt=""><button aria-label="Cerrar">✕</button>';
    v.addEventListener('click', function (ev) { if (ev.target.tagName === 'BUTTON') v.remove(); });
    document.body.appendChild(v);
  });

  // Indicador de conexión
  function red() { estadoRed.classList.toggle('sin-red', !navigator.onLine); estadoRed.title = navigator.onLine ? 'Con conexión' : 'Sin conexión (contenido guardado)'; }
  window.addEventListener('online', red); window.addEventListener('offline', red); red();

  // Arranque
  getJSON('data/indice.json').then(function (d) {
    indice = d;
    router();
    // Precarga de fichas para que funcionen sin conexión
    cargarTodas();
  }).catch(function (e) {
    vista.innerHTML = '<p class="vacio">No se pudo cargar el índice.<br><small>' + esc(e.message) + '</small></p>';
  });

  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () {}); });
  }
})();
