use std::fs;

fn part1(input: &str) -> u64 {
    todo!()
}

fn part2(input: &str) -> u64 {
    todo!()
}

fn main() {
    let path = format!(
        "{}/../inputs/{}.txt",
        env!("CARGO_MANIFEST_DIR"),
        env!("CARGO_BIN_NAME")
    );
    let input = fs::read_to_string(&path).unwrap_or_else(|err| panic!("{path}: {err}"));
    println!("Part One: {}", part1(&input));
    println!("Part Two: {}", part2(&input));
}

#[cfg(test)]
mod tests {
    use super::*;

    fn read_example() -> String {
        let path = format!(
            "{}/../inputs/{}_example.txt",
            env!("CARGO_MANIFEST_DIR"),
            env!("CARGO_BIN_NAME")
        );
        fs::read_to_string(&path).unwrap_or_else(|err| panic!("{path}: {err}"))
    }

    #[test]
    fn part1_example() {
        assert_eq!(part1(&read_example()), 0);
    }
}
