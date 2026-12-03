use std::env;
use std::path::PathBuf;

fn main() {
    println!("cargo:rerun-if-changed=build.rs");

    if env::var_os("CARGO_FEATURE_BUNDLED_MODEL").is_some() {
        let manifest_dir =
            PathBuf::from(env::var_os("CARGO_MANIFEST_DIR").expect("CARGO_MANIFEST_DIR not set"));
        let candidates = [
            manifest_dir.join("models").join("anotheropencc.aocc"),
            manifest_dir.join("..").join("models").join("anotheropencc.aocc"),
        ];

        for path in &candidates {
            if path.is_file() {
                let canon = path.canonicalize().unwrap_or_else(|_| path.clone());
                println!("cargo:rerun-if-changed={}", canon.display());
                println!("cargo:rustc-env=AOCC_BUNDLED_MODEL_PATH={}", canon.display());
                return;
            }
        }

        panic!(
            "Feature `bundled-model` enabled, but `anotheropencc.aocc` was not found in: {:?}",
            candidates
        );
    }
}
