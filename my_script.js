function changeBackground() {
    const colors = ['#f0f2f5', '#ffeaa7', '#dff9fb', '#fab1a0', '#dfe6e9'];
    const current = document.body.style.backgroundColor;
    let nextColor = colors[Math.floor(Math.random() * colors.length)];

    // чтобы цвет не повторялся сразу
    while (nextColor === current) {
        nextColor = colors[Math.floor(Math.random() * colors.length)];
    }

    document.body.style.backgroundColor = nextColor;
}

