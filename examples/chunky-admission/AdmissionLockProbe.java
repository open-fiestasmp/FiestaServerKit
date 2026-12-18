import java.nio.channels.FileChannel;
import java.nio.channels.FileLock;
import java.nio.channels.OverlappingFileLockException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;

public final class AdmissionLockProbe {
    public static void main(String[] args) throws Exception {
        Path state = Path.of(args[1]);
        Path lockPath = state.resolveSibling(state.getFileName() + ".lock");
        try (FileChannel channel = FileChannel.open(lockPath, StandardOpenOption.CREATE,
                StandardOpenOption.WRITE)) {
            if (args[0].equals("check")) {
                FileLock lock;
                try {
                    lock = channel.tryLock();
                } catch (OverlappingFileLockException ex) {
                    System.out.println("busy");
                    return;
                }
                if (lock == null) {
                    System.out.println("busy");
                    return;
                }
                try {
                    System.out.println(Files.exists(state) ? "held" : "released");
                } finally {
                    lock.release();
                }
                return;
            }

            try (FileLock ignored = channel.lock()) {
                Files.writeString(Path.of(args[2]), "ready");
                Path release = Path.of(args[3]);
                long deadline = System.nanoTime() + 10_000_000_000L;
                while (!Files.exists(release) && System.nanoTime() < deadline) {
                    Thread.sleep(10);
                }
                if (!Files.exists(release)) {
                    throw new IllegalStateException("timed out waiting for test release");
                }
            }
        }
    }
}
