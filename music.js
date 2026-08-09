var	song;		// Variable globale
var started = false;

function preload() {
	song = loadSound("data/2009_Toto_Mix.mp3");
}

function setup() {
	createCanvas(windowWidth,windowHeight);
}

function mousePressed() {
	startSound();
}

function touchStarted() {
	startSound();
	return false;
}

function startSound() {
	userStartAudio();
	if (!started) {
		song.play();
		started = true;
	}
}

function draw() {
	background(0);
	fill(255);
	textAlign(CENTER, CENTER);
	textSize(24);
	if (!started) {
		text("Click or tap to start the music", width / 2, height / 2);
	}
 }