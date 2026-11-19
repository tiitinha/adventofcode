use std::fs::read_to_string;

fn main() {
    let raw_input = read_to_string("../../input.txt").expect("File not found");
    let splitted_input: Vec<&str> = raw_input.split("\n\n").collect();
    let raw_trees = &splitted_input[splitted_input.len() - 1];
    let raw_presents = &splitted_input[..splitted_input.len() - 1];

    
}
