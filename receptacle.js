function setup() {
  createCanvas(windowWidth-1, windowHeight-4);
  x = width*0.5;       // Réceptacle au milieu du Canvas
  y = height*0.5;
}

function draw() {         // Animation executée a chaque frame
    background(0);        // On peint tout en noir
    let d = 200;          // diamètre de la fleur
    angleMode(RADIANS);
    
      framepersecond();

      let evalue = 0.1;
      receptacle(x, y, d, evalue, -frameCount/120);

    for(i = 0; i <= 7*PI/4; i += PI/4) {      
      push();
        fill(255/i, 0, 170/i);
        petale(d*cos(i), d*sin(i), 50, 50, frameCount/30);
      pop();
    }
}

// Receptacle de la fleur de diamètre d à la position (x, y), avec une rotation de rr, éclatement e 
function receptacle(x, y, d, e, rr) {
  fill(255, 150);
  translate(x, y);
  rotate(rr);
  circle( e*d/2, -e*d/2, d);   // Position relative !!!
  circle(-e*d/2, -e*d/2, d);
  circle(-e*d/2,  e*d/2, d);
  circle( e*d/2,  e*d/2, d);
}

// Petale à la position RELATIVE (xp, yp), largeur wp, hauteur hp, avec une rotation rp
function petale(xp, yp, wp, hp, rp) {
  translate(xp, yp);
  rotate(rp);
  rect(-wp/2, -hp/2, wp, hp);
}

function tige(thick) {
  translate(0, 0);
  rotate(0);
  rect(0, 0, -hp/2, wp, hp);
}

function framepersecond() {
  let fps = frameRate();
  fill(255);
  textSize(32);
  text("FRq : " + fps.toFixed(2), 25, 50);
}

