from pathlib import Path

from flask import Flask, render_template
from analyzer import DependencyAnalyzer
from visualizer import DependencyGraphVisualizer

app = Flask(__name__)

@app.route('/')
def index():
    project_path = app.root_path
    analyzer = DependencyAnalyzer(project_path)
    dependencies = analyzer.analyze()

    visualizer = DependencyGraphVisualizer(dependencies)
    visualizer.build_graph()
    output_dir = Path(app.static_folder)
    output_dir.mkdir(parents=True, exist_ok=True)
    visualizer.visualize(str(output_dir / 'dependency_graph.html'))

    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True)
