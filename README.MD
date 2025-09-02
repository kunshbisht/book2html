1. Install packages `pip install -r requirements.txt`
2. Add bookmark to your browser
   - Save with `javascript:navigator.clipboard.writeText([...document.querySelectorAll('.mint-post--view')].slice(0,-1).map(e=>e.outerHTML+'\n')).then(()=>alert('Copied!')).catch(()=>alert('Click page first!'));` as URL
3. Open all chapters, for each chapter:
   - Click on bookmark to copy chapter
   - Paste to an html page
4. Run `/Users/kunshmacbook/Documents/Python/book2html/main.py <file_path>`