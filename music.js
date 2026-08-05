var	song;		// Variable globale

function setup() {
	createCanvas(windowWidth,windowHeight);
	song = loadSound("2009_Toto_Mix.mp3", loaded);   		
}

function loaded() {
	song.play();
}

function draw() {
	background(0);
 }