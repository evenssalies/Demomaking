let bugs = [];                                      // Déclare un tableau local (un objet)

function setup() {
  createCanvas(windowWidth-1, windowHeight-4);
  for(i=0; i<100; i++) {
		let bug = new Jitter();                         // Classe Jitter -> objet bug
		bugs.push(new Jitter());                        // Concatène les éléments de Jitter au tableau bugs
		console.log(i + " x:" + bug.x + " y:" + bug.y)  // Ecrit dans la console
	}
}

function draw() {                                   // Animation executée a chaque frame
	background(0);
	for(i=0; i<bugs.length; i++) {
		let draw = bugs[i];
		draw.move();
		draw.display();
	}
		bugs[50].diameter = 200;                        // On modifie la fleur 50 ou 51 ?
}

// Classe Petale
class Petale {
  	constructor() {
    this.a = random(0, 50);
  	}
}

// Classe Jitter (un peu de perturbation)
class Jitter {
  constructor() {
   	this.x = random(width);                      // Place au hasard dans toute la fenêtre
   	this.y = random(height);
   	this.diameter = random(10, 50);              // Diamètre entre 10 et 50
   	this.speed = 1;
   	this.color = color(random(0, 255), random(0, 255), random(0, 255));  // Couleur RGB au hasard
   	this.petale = new Petale();  // Lien vers une proriété de Petale
  }

	move() {
    this.x += random(-this.speed, this.speed);
    this.y += random(-this.speed, this.speed);
  }

  display() {
   	fill(this.color);
   	ellipse(this.x, this.y, this.diameter + this.petale.a, this.diameter); // ellipse(x,y,rayonx,rayony)
  }
}