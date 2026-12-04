module Main (main) where
import Data.List (nub)

hasPeriod :: String -> Int -> Bool
hasPeriod barcode k = all consistent [0..k-1]
  where
    consistent i = length (nub (colors i)) <= 1
    colors i = filter (/= '?') (map (barcode !!) [i, i+k .. length barcode - 1])

minPeriod :: String -> Int
minPeriod barcode = until (hasPeriod barcode) (+1) 1

part1 :: String -> Int
part1 input = sum ( map minPeriod (lines input))

part2 :: String -> Int
part2 input = minPeriod (concat (lines input))

main :: IO ()
main = do
  input <- getContents
  putStrLn ("Part One: " ++ show (part1 input))
  putStrLn ("Part Two: " ++ show (part2 input))
