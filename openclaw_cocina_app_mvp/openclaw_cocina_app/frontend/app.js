const API = localStorage.getItem("OPENCLAW_COCINA_API") || "http://localhost:8000";

async function api(path, options = {}) {
  const res = await fetch(API + path, {
    headers: {"Content-Type": "application/json"},
    ...options
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

async function loadAll() {
  await Promise.all([
    loadCompra(),
    loadProductos(),
    loadRecetas(),
    loadCupones(),
    loadTickets()
  ]);
}

async function addCompra() {
  await api("/lista-compra", {
    method: "POST",
    body: JSON.stringify({
      nombre: document.getElementById("compraNombre").value,
      cantidad: Number(document.getElementById("compraCantidad").value || 1),
      unidad: document.getElementById("compraUnidad").value
    })
  });
  document.getElementById("compraNombre").value = "";
  loadCompra();
}

async function loadCompra() {
  const data = await api("/lista-compra");
  const ul = document.getElementById("listaCompra");
  ul.innerHTML = "";
  data.forEach(item => {
    const li = document.createElement("li");
    li.className = item.comprado ? "done" : "";
    li.innerHTML = `${item.nombre} · ${item.cantidad} ${item.unidad || ""}
      <button onclick="toggleCompra(${item.id}, ${!item.comprado})">${item.comprado ? "Pendiente" : "Comprado"}</button>
      <button onclick="deleteCompra(${item.id})">Borrar</button>`;
    ul.appendChild(li);
  });
}

async function toggleCompra(id, comprado) {
  await api(`/lista-compra/${id}/comprado?comprado=${comprado}`, {method: "PATCH"});
  loadCompra();
}

async function deleteCompra(id) {
  await api(`/lista-compra/${id}`, {method: "DELETE"});
  loadCompra();
}

async function addProducto() {
  await api("/productos", {
    method: "POST",
    body: JSON.stringify({
      nombre: document.getElementById("prodNombre").value,
      categoria: document.getElementById("prodCategoria").value,
      stock_actual: Number(document.getElementById("prodStock").value || 0)
    })
  });
  document.getElementById("prodNombre").value = "";
  loadProductos();
}

async function loadProductos() {
  const data = await api("/productos");
  const ul = document.getElementById("productos");
  ul.innerHTML = "";
  data.forEach(item => {
    const li = document.createElement("li");
    li.textContent = `${item.nombre} · ${item.categoria || "sin categoría"} · stock: ${item.stock_actual}`;
    ul.appendChild(li);
  });
}

async function addReceta() {
  await api("/recetas", {
    method: "POST",
    body: JSON.stringify({
      nombre: document.getElementById("recetaNombre").value,
      notas: document.getElementById("recetaNotas").value
    })
  });
  document.getElementById("recetaNombre").value = "";
  loadRecetas();
}

async function loadRecetas() {
  const data = await api("/recetas");
  const ul = document.getElementById("recetas");
  ul.innerHTML = "";
  data.forEach(item => {
    const li = document.createElement("li");
    li.textContent = `${item.nombre} · ${item.notas || ""}`;
    ul.appendChild(li);
  });
}

async function addCupon() {
  await api("/cupones", {
    method: "POST",
    body: JSON.stringify({
      supermercado: document.getElementById("cuponSuper").value,
      descripcion: document.getElementById("cuponDesc").value,
      fecha_caducidad: document.getElementById("cuponFecha").value
    })
  });
  document.getElementById("cuponDesc").value = "";
  loadCupones();
}

async function loadCupones() {
  const data = await api("/cupones");
  const ul = document.getElementById("cupones");
  ul.innerHTML = "";
  data.forEach(item => {
    const li = document.createElement("li");
    li.textContent = `${item.supermercado || "sin súper"} · ${item.descripcion} · caduca: ${item.fecha_caducidad || "sin fecha"}`;
    ul.appendChild(li);
  });
}

async function addTicket() {
  await api("/tickets", {
    method: "POST",
    body: JSON.stringify({
      supermercado: document.getElementById("ticketSuper").value,
      total: Number(document.getElementById("ticketTotal").value || 0),
      fecha: document.getElementById("ticketFecha").value
    })
  });
  document.getElementById("ticketTotal").value = "";
  loadTickets();
}

async function loadTickets() {
  const data = await api("/tickets");
  const ul = document.getElementById("tickets");
  ul.innerHTML = "";
  data.forEach(item => {
    const li = document.createElement("li");
    li.textContent = `${item.supermercado || "sin súper"} · ${item.total || 0} € · ${item.fecha || "sin fecha"}`;
    ul.appendChild(li);
  });
}

loadAll().catch(err => alert("Error conectando con API: " + err.message));
