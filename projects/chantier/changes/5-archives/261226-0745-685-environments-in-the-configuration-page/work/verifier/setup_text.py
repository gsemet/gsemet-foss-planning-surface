"""The made-up hand-written root file of the scratch surfaces."""

ROOT_FILE = """# The team's planning surface.
surface:
  slots: 4  # all projects together

# The machines that can run Drivers.
environments:
  # the desk one
  - name: Workstation
    main: yes
    tags: [linux, fast]
    slots: 3

  # carried in a bag
  - name: Laptop
    tags: [mac]
    slots: 1
    about: often closed in the evening
  - name: Spare
    slots: 2
# end of the machines

batch:
  slots: 3  # per batch
"""

