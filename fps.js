function setup() {
  createCanvas(200, 100);
}

function draw() {
  let fps = frameRate();
  background(50);
  fill(100);
  stroke(0);
  textSize(32);
  text("FPS : " + fps.toFixed(2), 10, 50);
}