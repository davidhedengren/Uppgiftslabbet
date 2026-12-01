'use strict';
// AI-banken 2026-12-01 (tools/bygg-ai-gangar-2026-12-01.py): gånglabyrinter utan öppna 2 × 2-block i kapitel 1.
// Gemensamma listor för tools/ai-gangar-2026-12-01.test.js och de äldre tester som hade de gamla labyrinterna
// inskrivna. De äldre testerna hoppar över OMRITADE; svaren räknas om ur figuren i ai-gangar-2026-12-01.test.js.
const OMRITADE=['1.01', '1.02', '1.06', '1.07', '1.15', '1.17', '1.18', '1.24', '1.25', '1.27', '1.31', '1.40', '1.43', '1.49', '1.50', '1.51', '1.53', '1.61', '1.62', '1.63', '1.83', '1.85', '1.86', '1.90', '1.99', '1.100', '1.101', '1.102', '1.103', '1.104'];
// Nya jämförelser mellan BFS och DFS: uppgift → [sort, etikett].
const JAMFOR={'1.01':['flest','e'],'1.02':['steg','e'],'1.07':['flest','e'],'1.31':['flest','d'],'1.43':['flest','e'],
 '1.53':['flest','e'],'1.62':['flest','e'],'1.63':['flest','e'],'1.85':['flest','e'],'1.86':['flest','e']};
// Före omritningen: område, delmoment, nivå, delkortens nivåer och svarstyper (ska vara oförändrade).
const FORE={
 '1.01':{omr:'bfs',familj:'BFS i labyrinter',niva:'C',delar:'CEEE',typer:'kort_text,kort_text,numeriskt,numeriskt'},
 '1.02':{omr:'dfs',familj:'DFS i labyrinter',niva:'C',delar:'CCEE',typer:'kort_text,kort_text,numeriskt,numeriskt'},
 '1.06':{omr:'bfs',familj:'BFS i labyrinter',niva:'E',delar:'EEE',typer:'kort_text,kort_text,alternativ'},
 '1.07':{omr:'dfs',familj:'DFS i labyrinter',niva:'C',delar:'CEEC',typer:'kort_text,kort_text,alternativ,alternativ'},
 '1.15':{omr:'bfs',familj:'BFS i labyrinter',niva:'C',delar:'EEC',typer:'kort_text,numeriskt,alternativ'},
 '1.17':{omr:'dfs',familj:'DFS i labyrinter',niva:'E',delar:'EEE',typer:'kort_text,kort_text,kort_text'},
 '1.18':{omr:'dfs',familj:'DFS i labyrinter',niva:'C',delar:'EEC',typer:'flera_delar,flera_delar,alternativ'},
 '1.24':{omr:'bfs',familj:'BFS i labyrinter',niva:'E',delar:'EEE',typer:'kort_text,numeriskt,numeriskt'},
 '1.25':{omr:'bfs',familj:'BFS i labyrinter',niva:'E',delar:'EEE',typer:'kort_text,alternativ,numeriskt'},
 '1.27':{omr:'dfs',familj:'DFS i labyrinter',niva:'E',delar:'EE',typer:'alternativ,kort_text'},
 '1.31':{omr:'dfs',familj:'DFS i labyrinter',niva:'C',delar:'CEC',typer:'kort_text,flera_delar,alternativ'},
 '1.40':{omr:'bfs',familj:'BFS i labyrinter',niva:'E',delar:'EEE',typer:'alternativ,numeriskt,numeriskt'},
 '1.43':{omr:'dfs',familj:'DFS i labyrinter',niva:'C',delar:'EEEC',typer:'alternativ,numeriskt,numeriskt,alternativ'},
 '1.49':{omr:'bfs',familj:'BFS i labyrinter',niva:'E',delar:'EEE',typer:'numeriskt,alternativ,numeriskt'},
 '1.50':{omr:'bfs',familj:'BFS i labyrinter',niva:'E',delar:'EEE',typer:'alternativ,numeriskt,numeriskt'},
 '1.51':{omr:'bfs',familj:'BFS i labyrinter',niva:'E',delar:'EE',typer:'numeriskt,alternativ'},
 '1.53':{omr:'dfs',familj:'DFS i labyrinter',niva:'C',delar:'EEEC',typer:'alternativ,numeriskt,numeriskt,alternativ'},
 '1.61':{omr:'bfs',familj:'BFS i labyrinter',niva:'E',delar:'EEE',typer:'numeriskt,alternativ,numeriskt'},
 '1.62':{omr:'dfs',familj:'DFS i labyrinter',niva:'C',delar:'EEEC',typer:'alternativ,numeriskt,numeriskt,alternativ'},
 '1.63':{omr:'dfs',familj:'DFS i labyrinter',niva:'C',delar:'EEEC',typer:'alternativ,numeriskt,numeriskt,alternativ'},
 '1.83':{omr:'bfs',familj:'BFS i labyrinter',niva:'C',delar:'EEEC',typer:'numeriskt,alternativ,numeriskt,numeriskt'},
 '1.85':{omr:'bfs',familj:'BFS i labyrinter',niva:'C',delar:'EEEC',typer:'numeriskt,numeriskt,alternativ,numeriskt'},
 '1.86':{omr:'bfs',familj:'BFS i labyrinter',niva:'C',delar:'EEEC',typer:'alternativ,numeriskt,numeriskt,numeriskt'},
 '1.90':{omr:'dfs',familj:'DFS i labyrinter',niva:'C',delar:'EEECC',typer:'alternativ,numeriskt,numeriskt,alternativ,numeriskt'},
 '1.99':{omr:'dfs',familj:'DFS i labyrinter',niva:'A',delar:'CCA',typer:'numeriskt,numeriskt,alternativ'},
 '1.100':{omr:'dfs',familj:'DFS i labyrinter',niva:'E',delar:'EEE',typer:'numeriskt,alternativ,alternativ'},
 '1.101':{omr:'dfs',familj:'DFS i labyrinter',niva:'E',delar:'EEE',typer:'numeriskt,alternativ,alternativ'},
 '1.102':{omr:'dfs',familj:'DFS i labyrinter',niva:'E',delar:'EEE',typer:'numeriskt,alternativ,alternativ'},
 '1.103':{omr:'dfs',familj:'DFS i labyrinter',niva:'E',delar:'EEE',typer:'numeriskt,alternativ,alternativ'},
 '1.104':{omr:'bfs',familj:'BFS i labyrinter',niva:'A',delar:'CCA',typer:'numeriskt,numeriskt,alternativ'},
};
module.exports={OMRITADE,JAMFOR,FORE};
