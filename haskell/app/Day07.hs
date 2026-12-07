module Main (main) where

type Position = (Int, Int)

data Instruction
  = At Position
  | From Position String
  | Between String String

parseNumber :: String -> Int
parseNumber ('+' : digits) = read digits
parseNumber text = read text

parsePair :: String -> Position
parsePair text = (parseNumber x, parseNumber (drop 1 y))
  where
    (x, y) = break (== ',') text

parseLine :: String -> (String, Instruction)
parseLine line =
  case words line of
    [name, "is", "at", pair] -> (name, At (parsePair pair))
    [name, "is", offset, "from", other] -> (name, From (parsePair offset) other)
    [name, "is", "between", a, "and", b] -> (name, Between a b)
    _ -> error ("unknown line: " ++ line)

locate :: [(String, Instruction)] -> String -> Position
locate instructions name =
  case lookup name instructions of
    Just (At position) -> position
    Just (From (dx, dy) other) ->
      let (x, y) = locate instructions other
       in (x + dx, y + dy)
    Just (Between a b) ->
      let (ax, ay) = locate instructions a
          (bx, by) = locate instructions b
       in ((ax + bx) `div` 2, (ay + by) `div` 2)
    Nothing -> error ("unknown location: " ++ name)

type Terms = [(String, Rational)]

data Equation = Equation Terms Rational

type Pivot = (String, Equation)

addTerm :: (String, Rational) -> Terms -> Terms
addTerm (name, c) [] = [(name, c)]
addTerm (name, c) ((other, d) : rest)
  | name == other && c + d == 0 = rest
  | name == other = (other, c + d) : rest
  | otherwise = (other, d) : addTerm (name, c) rest

scaleTerm :: Rational -> (String, Rational) -> (String, Rational)
scaleTerm k (name, c) = (name, k * c)

scale :: Rational -> Equation -> Equation
scale k (Equation terms constant) = Equation (map (scaleTerm k) terms) (k * constant)

add :: Equation -> Equation -> Equation
add (Equation terms constant) (Equation others otherConstant) =
  Equation (foldr addTerm terms others) (constant + otherConstant)

eliminate :: String -> Equation -> Equation -> Equation
eliminate name pivot equation@(Equation terms _) =
  case lookup name terms of
    Nothing -> equation
    Just c -> add equation (scale (negate c) pivot)

reduce :: [Pivot] -> Equation -> Equation
reduce [] equation = equation
reduce ((name, pivot) : rest) equation = reduce rest (eliminate name pivot equation)

updatePivot :: String -> Equation -> Pivot -> Pivot
updatePivot name pivot (other, equation) = (other, eliminate name pivot equation)

solve :: [Pivot] -> [Equation] -> [Pivot]
solve pivots [] = pivots
solve pivots (equation : rest) =
  case reduce pivots equation of
    Equation [] _ -> solve pivots rest
    Equation ((name, c) : terms) constant ->
      let pivot = scale (1 / c) (Equation ((name, c) : terms) constant)
       in solve ((name, pivot) : map (updatePivot name pivot) pivots) rest

toEquation :: (Position -> Int) -> (String, Instruction) -> Equation
toEquation coordinate (name, At position) =
  Equation [(name, 1)] (fromIntegral (coordinate position))
toEquation coordinate (name, From offset other) =
  Equation (addTerm (other, -1) [(name, 1)]) (fromIntegral (coordinate offset))
toEquation _ (name, Between a b) =
  Equation (addTerm (b, -1) (addTerm (a, -1) [(name, 2)])) 0

solveAxis :: [(String, Instruction)] -> (Position -> Int) -> String -> Int
solveAxis instructions coordinate name =
  case lookup name (solve [] (map (toEquation coordinate) instructions)) of
    Just (Equation [(_, 1)] constant) -> round constant
    _ -> error ("cannot determine location: " ++ name)

part1 :: String -> Position
part1 input = locate (map parseLine (lines input)) "SHOVEL"

part2 :: String -> Position
part2 input = (solveAxis instructions fst "X", solveAxis instructions snd "X")
  where
    instructions = map parseLine (lines input)

showPosition :: Position -> String
showPosition (x, y) = show x ++ "," ++ show y

main :: IO ()
main = do
  input <- getContents
  putStrLn ("Part One: " ++ showPosition (part1 input))
  putStrLn ("Part Two: " ++ showPosition (part2 input))
