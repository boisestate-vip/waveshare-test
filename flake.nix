{
  inputs = {
    nix-ros-overlay.url = "github:lopsided98/nix-ros-overlay/master";
    nixpkgs.follows = "nix-ros-overlay/nixpkgs";
  };
  outputs = { self, nix-ros-overlay, nixpkgs }:
    nix-ros-overlay.inputs.flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs {
          inherit system;
          overlays = [ nix-ros-overlay.overlays.default ];
        };
      in {
        devShells.default = let
          rosPackages = with pkgs.rosPackages.jazzy; [
            ros-core
            ament-cmake
            ament-cmake-core
            tf2
            tf2-eigen
            tf2-msgs
            tf2-sensor-msgs
            tf2-ros
            tf2-tools
            rviz2
            xacro
            joint-state-publisher
            robot-state-publisher
            rqt-graph
            rqt-gui
            rqt
          ];
          packages = with pkgs; [
            colcon
            clang
            gccNGPackages_15.libgomp
            openvr
            libGL
            libuuid

            (pkgs.rosPackages.jazzy.buildEnv {
              underlay = true;
              paths = rosPackages;
            })
          ];
        in pkgs.mkShell {
          name = "ROS2 Hello World";
          inherit packages;
          
          shellHook = ''
            export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:${pkgs.lib.makeLibraryPath (packages ++ rosPackages)}
            # export OPENVR_DIRECTORY=${pkgs.openvr}
            export OPENVR_DIRECTORY=/home/cedar/dev/temp/openvr
            source install/setup.sh
          '';
        };
      });

  nixConfig = {
    extra-substituters = [ "https://attic.iid.ciirc.cvut.cz/ros" ];
    extra-trusted-public-keys = [ "ros:JR95vUYsShSqfA1VTYoFt1Nz6uXasm5QrcOsGry9f6Q=" ];
  };
}
