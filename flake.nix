{
  description = "Digitalisierer reproducible development environment";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/fa1373130d5a21c040a47c5dbe1913d59ed91808";
  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
      python = pkgs.python312.withPackages (ps: with ps; [
        pillow img2pdf pytest mypy setuptools
      ]);
    in {
      devShells.${system}.default = pkgs.mkShell {
        packages = [ python pkgs.ffmpeg ];
      };
    };
}
