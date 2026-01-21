alert('Bienvenido al sitio');

let miventana;

function openWin(){
    miventana = window.open('https://www.google.com', 'miventana', 'width=800', 'height=600');
}
function closeWin(){
    miventana.close();
}

function diahora(){
    fecha = Date();
    document.getElementById('fecha').innerHTML = fecha;
}
function contadorVisitas(){
    if(localStorage.getItem('visitas')){
        let visitas = parseInt(localStorage.getItem('visitas')) + 1 ;
        localStorage.setItem('visitas', visitas);
        document.getElementById('visitas').textContent = visitas;
    }
    else{
        localStorage.setItem('visitas',1);
        document.getElementById('visitas').textContent = 1;
    }
}
function resetearVisitas(){
    localStorage.setItem('visitas',0);
    document.getElementById('visitas').textContent = 0;
    alert('¡Contador a 0!');
}

window.onload = contadorVisitas;