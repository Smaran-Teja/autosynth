{
  description = "Flake for Synth";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs?ref=nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs {
          inherit system;
          config = { allowUnfree = true; };
        };
        python = pkgs.python312;
        pythonPackages = python.pkgs;

        pythonEnvironment = python.withPackages (ps:
          with ps; [
            pip
            openai
            python-dotenv
            pytest
            typing-extensions
            sortedcontainers
            attrs
          ]);

      in {
        devShells.default = pkgs.mkShell {
          buildInputs =
            [ pkgs.python312 pythonEnvironment pkgs.openssl ];

          shellHook = ''
            source .env

            echo "synth development environment loaded"
            echo "Python version: ${python.version}"
          '';
        };
      });
 }
