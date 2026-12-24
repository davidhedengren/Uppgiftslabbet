# Labyrinter med samma sammanhang som en annan uppgift får egna (språkgranskning 2026-12-23): 1.49 var samma lager som 1.48,
# och 1.100–1.103 återanvände 1.86–1.89. 1.87 sa ”söker … söker”. Körs med tools/sprak/ai_byt.py. Ledtrådarna står i
# tools/ai_egna_ledtradar.py.
R = {
    '1.49': [('Rutnätet visar ett lager. En robot startar i den gröna rutan och ska hämta en låda i den röda rutan.',
              'Rutnätet visar korridorerna i en skola. En budrobot startar i den gröna rutan och ska lämna post i den röda rutan.')],
    '1.87': [('En räddningsrobot söker igenom ett rasat hus. Den söker med DFS.',
              'En räddningsrobot letar efter överlevande i ett rasat hus. Den söker med DFS.')],
    '1.100': [('En figur i ett datorspel ska ta sig till utgången. Spelet söker vägen med DFS.',
               'En app hjälper besökare genom en majslabyrint. Den söker vägen till utgången med DFS.')],
    '1.101': [('En räddningsrobot söker igenom ett rasat hus. Den söker med DFS.',
               'En inspektionsrobot kryper genom ventilationstrummorna i en skola och letar efter ett stopp. Den söker med DFS.')],
    '1.102': [('En gräsklipparrobot ska tillbaka till sin station. Den söker vägen med DFS.',
               'En robot i ett växthus ska ta sig mellan odlingsbäddarna till vattenkranen. Den söker vägen med DFS.')],
    '1.103': [('En drönare flyger mellan hyllorna i ett lager. Den söker vägen med DFS.',
               'En undervattensrobot utforskar ett vrak och letar efter skeppsklockan. Den söker med DFS.')],
}
