cd ../output
ls -la
rsync -avz --progress --no-o ./ fulcrum:~/fulcrum
