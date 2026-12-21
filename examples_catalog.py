"""
example_catalog.py
------------------
Central catalog of available example modules.
Each entry maps a string key to its corresponding example implementation.
"""
from examples import (
    compose_rbg,
    download_and_compose_scene,
    download_scene,
    echo,
    image_piramide,
    pansharpening_scene,
    python_version,
    state_outline,
    sum,
    example_download_and_rgb_es,
    example_mosaic,
    example_workflow,
    list_cities
)

available_examples = {
    "list_cities": list_cities,  
    "python_version": python_version,  # exemplo sem parametros
    "echo": echo,  # exemplo com um parametro
    "sum": sum,  # exemplo com dois parametros
    "download_scene": download_scene,
    "state_outline": state_outline,
    "download_and_compose_scene": download_and_compose_scene,
    "example_download_and_rgb_es": example_download_and_rgb_es,
    "example_mosaic": example_mosaic,
    "image_piramide": image_piramide,
    "compose_rgb": compose_rbg,
    "pansharpening_scene": pansharpening_scene,
    "example_workflow": example_workflow,

}
