const header = document.querySelector('header');

window.addEventListener('scroll', function() {
    header.classList.toggle('sticky', window.scrollY > 60)
});

const imagenes = [
    'img/alpha.jpeg',
    'img/alpha2.jpeg',
    'img/alpha3.jpeg',
    'img/alpha4.jpeg'
]

const heroSection = document.querySelector('.hero');
const intervalo = 5000;
let indiceImagen = 0;

function cambiarImagen() {
    heroSection.style.backgroundImage = `linear-gradient(to left,
    rgba(59, 218, 247, 0.7),
    rgba(47, 151, 196, 0.7),
    rgba(202, 118, 235, 0.7)
    ), url(${imagenes[indiceImagen]})`;
    indiceImagen = (indiceImagen + 1) % imagenes.length;
}
setInterval(cambiarImagen, intervalo)

let menu = document.querySelector('#menu-icon');
let navbar = document.querySelector('.menu');

menu.onclick = () => {
    navbar.classList.toggle('open');
};

var typed = new Typed('#typed', {
    strings: ['<i>Descubre piezas tecnologicas</i>',
        'Consultar Precios ',
        'Precios Acequibles',
        'Variedad en componentes'
    ],
    
    typeSpeed: 50,
    backSpeed: 50,
    loop: true,
    cursorChar: ""
})

