import researchProject from '../models.py';

const aboutSection = document.getElementById('about-section')

const tags_split = about_view.tags.split(',');
tags_split.forEach(element => {
    
    const tagElement = document.createElement('span')
    tagElement.classList.add('tag')
    tagElement.textContent = element.trim()
    aboutSection.appendChild(tagElement)
    
});