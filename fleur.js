//  Variables globales
let x;
let y;

function setup() {
  frameRate(50);

  createCanvas(windowWidth - 1, windowHeight - 25);
  x = width * 0.5 ;                               // Référentiel global
  y = height * 0.5;

  fleur = new Fleur();
}

function draw() {                                 // Animation executée a chaque frame
  
  angleMode(RADIANS);                             // Angles en radians

  // Couleur du fond avec repère cartésien
  background(0);                                  // On peint tout en noir
  stroke(66);
  strokeWeight(1);
  line(x, 0,  x,    2*y);
  line(0, y,  2*x,  y);

  // FPS
  framepersecond();

  fleur.draw();
}

//  Objet fleur
class Fleur {
  constructor() {
    this.tige = new Tige();
    this.receptacle = new Receptacle();
    this.petale = new Petale();
  }
  draw() {
    this.tige.draw();
    this.receptacle.draw();
  }
}

//  Prototype tige !!!!!!!!!! changer en classe !!!!
class Tige {
  constructor() {
    this.x1 = 0;
    this.y1 = 60;
    this.x2 = 0;
    this.y2 = 0;
    this.x3 = -15;
    this.y3 = -20;
    this.x4 = 15;
    this.y4 = -60;
    this.tx = 0;
    this.ty = 0;
    this.ro = 0;
    this.sc = 0.5*(1+sqrt(5));                     // Nombre d'or;
    this.co = 255;
  }
  draw() {
    translate(x+this.tx, y+this.ty);
    rotate(this.ro);
    noFill();
    stroke(cos(frameCount/60)*this.co, 255*this.co, 0.1*this.co);
    strokeWeight(6);
    bezier( this.sc*this.x1*cos(frameCount), this.sc*this.y1,
            this.sc*this.x2, this.sc*this.y2,
            this.sc*this.x3, this.sc*this.y3,
            this.sc*this.x4, this.sc*this.y4);
  }
}

//  Classe du réceptacle
class Receptacle {
  constructor() {
  this.x1 = 0;
  this.y1 = 0;
  this.x2 = 15;
  this.y2 = -20;
  this.x3 = 15;
  this.y3 = -60;
  this.x4 = -15;
  this.y4 = -20;
  this.tx = 0;
  this.ty = 0;
  this.ro = 0;
  this.sc = 0.5*(1+sqrt(5));                     // Nombre d'or
  this.co = 255;
  }
  draw() {
    translate(this.tx, this.ty);
    rotate(this.ro);
    noFill();
    stroke(255);
    strokeWeight(1);
    quad( this.sc*this.x1, this.sc*this.y1,
          this.sc*this.x2, this.sc*this.y2,
          this.sc*this.x3, this.sc*this.y3,
          this.sc*this.x4, this.sc*this.y4);
  }
}

//  Objet pétale (littératl)
class Petale {
  constructor() {
  }
}

function framepersecond() {
  let fps = frameRate();
  fill(200);
  textSize(32);
  text("fps : " + fps.toFixed(2), 25, 25);
}