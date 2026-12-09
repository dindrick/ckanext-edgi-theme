from setuptools import setup, find_packages

setup(
    name='ckanext-edgi-theme',
    version='0.1.0',
    packages=find_packages(),
    namespace_packages=['ckanext'],
    include_package_data=True,
    package_data={'ckanext.edgi_theme': ['templates/*.html', 'templates/*/*.html']},
    entry_points='''
        [ckan.plugins]
        edgi_theme=ckanext.edgi_theme.plugin:EDGI_Theme
    ''',
)
