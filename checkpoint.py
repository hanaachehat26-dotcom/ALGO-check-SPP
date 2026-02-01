ALGORITHM SommeElementsDistincts
VAR
    set1, set2: ARRAY_OF INTEGER[10];
    i, j: INTEGER;
    somme: INTEGER := 0;
    trouve: BOOLEAN;
BEGIN
    // Initialisation des ensembles (exemple)
    set1 := [3, 1, 7, 9];
    set2 := [2, 4, 1, 9, 3];
    
    // Éléments de set1 non présents dans set2
    FOR i FROM 0 TO set1.length-1 DO
        trouve := FALSE;
        FOR j FROM 0 TO set2.length-1 DO
            IF (set1[i] = set2[j]) THEN
                trouve := TRUE;
                BREAK;
            END_IF
        END_FOR
        IF (trouve = FALSE) THEN
            somme := somme + set1[i];
        END_IF
    END_FOR
    
    // Éléments de set2 non présents dans set1
    FOR i FROM 0 TO set2.length-1 DO
        trouve := FALSE;
        FOR j FROM 0 TO set1.length-1 DO
            IF (set2[i] = set1[j]) THEN
                trouve := TRUE;
                BREAK;
            END_IF
        END_FOR
        IF (trouve = FALSE) THEN
            somme := somme + set2[i];
        END_IF
    END_FOR
    
    Write("Somme des éléments distincts : ", somme);
ENDALGORITHM OrthogonaliteVecteurs
VAR
    v1, v2: ARRAY_OF REAL[10];
    ps: REAL;
    n, taille, i, j: INTEGER;
    
    // Procédure produit scalaire (passage par référence pour ps)
    PROCEDURE dot_procedure(VAR v1, v2: ARRAY_OF REAL; taille: INTEGER; VAR ps: REAL)
    VAR
        k: INTEGER;
    BEGIN
        ps := 0.0;
        FOR k FROM 0 TO taille-1 DO
            ps := ps + (v1[k] * v2[k]);
        END_FOR
    END

    // Fonction produit scalaire (retourne un réel)
    FUNCTION dot_function(v1, v2: ARRAY_OF REAL; taille: INTEGER): REAL
    VAR
        k: INTEGER;
        res: REAL := 0.0;
    BEGIN
        FOR k FROM 0 TO taille-1 DO
            res := res + (v1[k] * v2[k]);
        END_FOR
        RETURN res;
    END

BEGIN
    Write("Nombre de couples de vecteurs à tester : ");
    Read(n);
    Write("Taille des vecteurs : ");
    Read(taille);
    
    FOR i FROM 1 TO n DO
        Write("Vecteur 1 du couple ", i, " : ");
        FOR j FROM 0 TO taille-1 DO
            Read(v1[j]);
        END_FOR
        Write("Vecteur 2 du couple ", i, " : ");
        FOR j FROM 0 TO taille-1 DO
            Read(v2[j]);
        END_FOR
        
        // Avec procédure
        dot_procedure(v1, v2, taille, ps);
        // Avec fonction : ps := dot_function(v1, v2, taille);
        
        IF (ps = 0.0) THEN
            Write("Les vecteurs sont orthogonaux.");
        ELSE
            Write("Les vecteurs ne sont pas orthogonaux.");
        END_IF
    END_FOR
END

