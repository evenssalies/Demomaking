   function setup() {
    createCanvas(300, 300, WEBGL);
   }

// Le texte ne s'affiche pas :(
   function draw() {
      let fps = frameRate();
      fill(0);
      box(50);
      textSize(32);
      stroke(0);
      text("FPS : " + fps.toFixed(2), 600, 650);
}

	  function draw() {

      

    background(200);
  	rotateX(frameCount * 0.025);
  	rotateY(frameCount * 0.025);
  	fill(50);
  	box(50);
  	rotateX(frameCount * 0.05);
  	rotateY(frameCount * 0.05);
  	noFill(100);
  	box(100);
    
   
      
}
